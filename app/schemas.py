from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CategoriaResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None


class PuntoCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    categoria_id: int
    latitud: float
    longitud: float
    estado: str = "activo"


class PuntoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None
    categoria_id: int
    categoria: str
    latitud: float
    longitud: float
    estado: str
    fecha_creacion: datetime


class ActividadCreate(BaseModel):
    punto_id: int
    tipo: str
    descripcion: str
    responsable: Optional[str] = None


class ActividadResponse(BaseModel):
    id: int
    punto_id: int
    tipo: str
    descripcion: str
    responsable: Optional[str] = None
    fecha_actividad: datetime