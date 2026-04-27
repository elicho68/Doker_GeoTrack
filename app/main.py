from fastapi import FastAPI, Depends, HTTPException, Form, Request
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi.staticfiles import StaticFiles
import os
from fastapi.responses import FileResponse, RedirectResponse
from database import get_db
from schemas import PuntoCreate, ActividadCreate

app = FastAPI(
    title="GeoTrack",
    description="Sistema de Registro y Seguimiento de Puntos de Interés con Base de Datos Geoespacial",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")

APP_USER = os.getenv("APP_USER", "admin")
APP_PASSWORD = os.getenv("APP_PASSWORD", "admin123")


def esta_logueado(request: Request):
    return request.cookies.get("geotrack_login") == "ok"


@app.get("/login")
def login_page():
    return FileResponse("static/login.html")


@app.post("/login")
def login(usuario: str = Form(...), password: str = Form(...)):
    if usuario == APP_USER and password == APP_PASSWORD:
        response = RedirectResponse(url="/dashboard", status_code=302)
        response.set_cookie(
            key="geotrack_login",
            value="ok",
            httponly=True
        )
        return response

    return RedirectResponse(url="/login?error=1", status_code=302)


@app.get("/dashboard")
def dashboard(request: Request):
    if not esta_logueado(request):
        return RedirectResponse(url="/login", status_code=302)

    return FileResponse("static/dashboard.html")


@app.get("/logout")
def logout():
    response = RedirectResponse(url="/login", status_code=302)
    response.delete_cookie("geotrack_login")
    return response

@app.get("/mapa")
def ver_mapa(request: Request):
    if not esta_logueado(request):
        return RedirectResponse(url="/login", status_code=302)

    return FileResponse("static/index.html")

@app.get("/")
def inicio():
    return {
        "sistema": "GeoTrack",
        "mensaje": "API funcionando correctamente",
        "docs": "/docs"
    }


@app.get("/categorias")
def listar_categorias(db: Session = Depends(get_db)):
    query = text("""
        SELECT id, nombre, descripcion
        FROM categorias
        ORDER BY id;
    """)

    result = db.execute(query).mappings().all()
    return list(result)


@app.get("/puntos")
def listar_puntos(db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            p.id,
            p.nombre,
            p.descripcion,
            p.categoria_id,
            c.nombre AS categoria,
            p.latitud,
            p.longitud,
            p.estado,
            p.fecha_creacion
        FROM puntos_interes p
        INNER JOIN categorias c ON c.id = p.categoria_id
        ORDER BY p.id;
    """)

    result = db.execute(query).mappings().all()
    return list(result)


@app.post("/puntos")
def crear_punto(punto: PuntoCreate, db: Session = Depends(get_db)):
    validar_categoria = text("""
        SELECT id
        FROM categorias
        WHERE id = :categoria_id;
    """)

    categoria = db.execute(
        validar_categoria,
        {"categoria_id": punto.categoria_id}
    ).mappings().first()

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="La categoría indicada no existe"
        )

    query = text("""
        INSERT INTO puntos_interes
        (
            nombre,
            descripcion,
            categoria_id,
            latitud,
            longitud,
            ubicacion,
            estado
        )
        VALUES
        (
            :nombre,
            :descripcion,
            :categoria_id,
            :latitud,
            :longitud,
            ST_SetSRID(ST_MakePoint(:longitud, :latitud), 4326)::geography,
            :estado
        )
        RETURNING 
            id,
            nombre,
            descripcion,
            categoria_id,
            latitud,
            longitud,
            estado,
            fecha_creacion;
    """)

    result = db.execute(query, punto.dict()).mappings().first()
    db.commit()

    return result


@app.get("/puntos/nuevo")
def nuevo_punto(request: Request):
    if not esta_logueado(request):
        return RedirectResponse(url="/login")

    return FileResponse("static/nuevo-punto.html")


@app.get("/actividades/form")
def formulario_actividad(request: Request):
    if not esta_logueado(request):
        return RedirectResponse(url="/login", status_code=302)

    return FileResponse("static/actividad.html")



@app.get("/puntos/categoria/{categoria_id}")
def filtrar_por_categoria(categoria_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            p.id,
            p.nombre,
            p.descripcion,
            p.categoria_id,
            c.nombre AS categoria,
            p.latitud,
            p.longitud,
            p.estado,
            p.fecha_creacion
        FROM puntos_interes p
        INNER JOIN categorias c ON c.id = p.categoria_id
        WHERE p.categoria_id = :categoria_id
        ORDER BY p.id;
    """)

    result = db.execute(
        query,
        {"categoria_id": categoria_id}
    ).mappings().all()

    return list(result)


@app.get("/puntos/proximidad")
def buscar_por_proximidad(
    latitud: float,
    longitud: float,
    radio_metros: int,
    db: Session = Depends(get_db)
):
    query = text("""
        SELECT 
            p.id,
            p.nombre,
            p.descripcion,
            p.categoria_id,
            c.nombre AS categoria,
            p.latitud,
            p.longitud,
            p.estado,
            ROUND(
                ST_Distance(
                    p.ubicacion,
                    ST_SetSRID(ST_MakePoint(:longitud, :latitud), 4326)::geography
                )::numeric,
                2
            ) AS distancia_metros
        FROM puntos_interes p
        INNER JOIN categorias c ON c.id = p.categoria_id
        WHERE ST_DWithin(
            p.ubicacion,
            ST_SetSRID(ST_MakePoint(:longitud, :latitud), 4326)::geography,
            :radio_metros
        )
        ORDER BY distancia_metros;
    """)

    result = db.execute(
        query,
        {
            "latitud": latitud,
            "longitud": longitud,
            "radio_metros": radio_metros
        }
    ).mappings().all()

    return list(result)


@app.post("/actividades")
def crear_actividad(actividad: ActividadCreate, db: Session = Depends(get_db)):
    validar_punto = text("""
        SELECT id
        FROM puntos_interes
        WHERE id = :punto_id;
    """)

    punto = db.execute(
        validar_punto,
        {"punto_id": actividad.punto_id}
    ).mappings().first()

    if not punto:
        raise HTTPException(
            status_code=404,
            detail="El punto de interés indicado no existe"
        )

    query = text("""
        INSERT INTO actividades
        (
            punto_id,
            tipo,
            descripcion,
            responsable
        )
        VALUES
        (
            :punto_id,
            :tipo,
            :descripcion,
            :responsable
        )
        RETURNING 
            id,
            punto_id,
            tipo,
            descripcion,
            responsable,
            fecha_actividad;
    """)

    result = db.execute(query, actividad.dict()).mappings().first()
    db.commit()

    return result


@app.get("/puntos/{punto_id}/actividades")
def listar_actividades_por_punto(
    punto_id: int,
    db: Session = Depends(get_db)
):
    validar_punto = text("""
        SELECT id, nombre
        FROM puntos_interes
        WHERE id = :punto_id;
    """)

    punto = db.execute(
        validar_punto,
        {"punto_id": punto_id}
    ).mappings().first()

    if not punto:
        raise HTTPException(
            status_code=404,
            detail="El punto de interés indicado no existe"
        )

    query = text("""
        SELECT 
            id,
            punto_id,
            tipo,
            descripcion,
            responsable,
            fecha_actividad
        FROM actividades
        WHERE punto_id = :punto_id
        ORDER BY fecha_actividad DESC;
    """)

    actividades = db.execute(
        query,
        {"punto_id": punto_id}
    ).mappings().all()

    return {
        "punto": punto,
        "actividades": list(actividades)
    }           

@app.get("/listado")
def listado(request: Request):
    if not esta_logueado(request):
        return RedirectResponse(url="/login")

    return FileResponse("static/listado.html")