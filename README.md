# 🌍 GeoTrack – Sistema de Registro y Seguimiento de Puntos de Interés

## 📌 Descripción

GeoTrack es una aplicación web desarrollada como solución para la gestión de puntos de interés con ubicación geográfica, utilizando una base de datos geoespacial.

El sistema permite registrar, consultar y visualizar puntos en un mapa interactivo, así como llevar un historial de actividades asociadas a cada ubicación.


## 🎯 Objetivo

Diseñar e implementar una arquitectura basada en contenedores que permita:

* Registro de puntos de interés
* Consulta de información geográfica
* Búsqueda por proximidad
* Gestión de actividades por punto
* Visualización en mapa interactivo

## 🧱 Arquitectura del Sistema

Usuario (Navegador)
        ↓
     Nginx (Proxy)
        ↓
     FastAPI (Backend)
        ↓
PostgreSQL + PostGIS (Base de datos)


## 🛠️ Tecnologías utilizadas

| Componente    | Tecnología              |
| ------------- | ----------------------- |
| Backend       | FastAPI (Python)        |
| Base de datos | PostgreSQL + PostGIS    |
| Proxy         | Nginx                   |
| Contenedores  | Docker + Docker Compose |
| Frontend      | HTML + CSS + JavaScript |
| Mapas         | Leaflet.js              |
| Estilos       | CSS personalizado       |


## ⚙️ Requisitos

* Docker Desktop instalado
* Docker Compose habilitado
* Navegador web


## 🚀 Instalación y ejecución

### 1. Clonar repositorio


git clone https://github.com/elicho68/Doker_GeoTrack.git
cd geotrack

### 2. Configurar variables de entorno

Crear archivo .env basado en .env.example:

POSTGRES_DB=geotrack_db
POSTGRES_USER=geotrack_user
POSTGRES_PASSWORD=geotrack123
DATABASE_URL=postgresql://geotrack_user:geotrack123@db:5432/geotrack_db

APP_USER=admin
APP_PASSWORD=admin123

### 3. Levantar sistema

docker compose up --build

### 4. Acceso al sistema

* 🔐 Login:
  http://localhost/login

* 🧭 Dashboard:
  http://localhost/dashboard

* 🗺️ Mapa:
  http://localhost/mapa

* 📊 Listado:
  http://localhost/listado

* ⚙️ API Swagger:
  http://localhost/docs


### 5. Detener sistema

docker compose down

## 🔐 Credenciales de acceso

Usuario: admin
Contraseña: admin123

## 📦 Funcionalidades

### 📍 Gestión de puntos

* Crear puntos de interés
* Consultar puntos registrados
* Filtrar por categoría
* Búsqueda geoespacial por proximidad

### 🗺️ Visualización en mapa

* Mapa interactivo con Leaflet
* Marcadores dinámicos
* Información detallada por punto

### 📝 Gestión de actividades

* Registro de actividades por punto
* Tipos: visita, inspección, mantenimiento
* Historial de actividades integrado al mapa

### 📊 Interfaz web

* Login de usuario
* Dashboard central
* Formularios de registro
* Tabla con búsqueda de puntos

## 🗃️ Persistencia de datos

* Uso de volumen Docker:


geotrack_postgres_data

Esto garantiza que la información persista incluso si los contenedores se eliminan.


## 🔗 Comunicación entre servicios

* Red Docker personalizada:

geotrack_network

Permite la comunicación interna entre:

* Nginx → FastAPI
* FastAPI → PostgreSQL

## 📊 Base de datos

Se utiliza PostgreSQL con extensión PostGIS para:

* Almacenamiento geoespacial
* Cálculo de distancias
* Búsqueda por radio

## 📌 Endpoints principales

| Método | Endpoint                 | Descripción       |
| ------ | ------------------------ | ----------------- |
| GET    | /puntos                  | Listar puntos     |
| POST   | /puntos                  | Crear punto       |
| GET    | /categorias              | Listar categorías |
| GET    | /puntos/proximidad       | Buscar por radio  |
| POST   | /actividades             | Crear actividad   |
| GET    | /puntos/{id}/actividades | Ver actividades   |


## 🚧 Dificultades encontradas

* Configuración de Docker en Windows (permisos)
* Integración de PostGIS
* Manejo de formularios en FastAPI
* Sincronización entre frontend y API


## ✅ Soluciones aplicadas

* Uso de WSL2 para compatibilidad Docker
* Instalación de "python-multipart" para formularios
* Uso de Leaflet para visualización sin API externa
* Implementación de login simple con cookies


## 📽️ Demostración

El sistema permite demostrar:

* Levantamiento con Docker Compose
* Registro de puntos
* Visualización en mapa
* Registro de actividades
* Persistencia de datos


## 📌 Autor

Proyecto desarrollado por:

**Eli Ochoa**
Depto. Informática


## 🏁 Conclusión

GeoTrack demuestra la integración de tecnologías modernas para la gestión de datos geoespaciales, implementando una arquitectura escalable basada en contenedores y una interfaz web funcional orientada a sistemas reales.
