CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS categorias (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    descripcion TEXT
);

CREATE TABLE IF NOT EXISTS puntos_interes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    descripcion TEXT,
    categoria_id INTEGER NOT NULL REFERENCES categorias(id),
    latitud DOUBLE PRECISION NOT NULL,
    longitud DOUBLE PRECISION NOT NULL,
    ubicacion GEOGRAPHY(Point, 4326) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'activo',
    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS actividades (
    id SERIAL PRIMARY KEY,
    punto_id INTEGER NOT NULL REFERENCES puntos_interes(id) ON DELETE CASCADE,
    tipo VARCHAR(50) NOT NULL,
    descripcion TEXT NOT NULL,
    responsable VARCHAR(100),
    fecha_actividad TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_puntos_ubicacion
ON puntos_interes
USING GIST (ubicacion);

CREATE INDEX IF NOT EXISTS idx_puntos_categoria
ON puntos_interes (categoria_id);

CREATE INDEX IF NOT EXISTS idx_actividades_punto
ON actividades (punto_id);

INSERT INTO categorias (nombre, descripcion) VALUES
('Cultural', 'Lugares históricos, monumentos y sitios patrimoniales'),
('Natural', 'Lugares naturales, lagos, volcanes y reservas'),
('Servicio', 'Gasolineras, hospitales, estaciones y servicios públicos'),
('Técnico', 'Puntos asociados a mantenimiento, inspección o soporte'),
('Incidente', 'Puntos donde se registran eventos o incidentes')
ON CONFLICT (nombre) DO NOTHING;

INSERT INTO puntos_interes
(nombre, descripcion, categoria_id, latitud, longitud, ubicacion, estado)
VALUES
(
    'Palacio Nacional',
    'Edificio histórico ubicado en el centro de la ciudad de Guatemala',
    (SELECT id FROM categorias WHERE nombre = 'Cultural'),
    14.6417,
    -90.5133,
    ST_SetSRID(ST_MakePoint(-90.5133, 14.6417), 4326)::geography,
    'activo'
),
(
    'Antigua Guatemala',
    'Ciudad colonial reconocida por su valor histórico y turístico',
    (SELECT id FROM categorias WHERE nombre = 'Cultural'),
    14.5586,
    -90.7339,
    ST_SetSRID(ST_MakePoint(-90.7339, 14.5586), 4326)::geography,
    'activo'
),
(
    'Lago de Atitlán',
    'Destino natural turístico rodeado de volcanes',
    (SELECT id FROM categorias WHERE nombre = 'Natural'),
    14.6907,
    -91.2025,
    ST_SetSRID(ST_MakePoint(-91.2025, 14.6907), 4326)::geography,
    'activo'
),
(
    'Gasolinera Central',
    'Estación de servicio usada como punto de referencia operativo',
    (SELECT id FROM categorias WHERE nombre = 'Servicio'),
    14.6200,
    -90.5200,
    ST_SetSRID(ST_MakePoint(-90.5200, 14.6200), 4326)::geography,
    'activo'
),
(
    'Zona de Inspección Técnica',
    'Punto utilizado para control, revisión y seguimiento técnico',
    (SELECT id FROM categorias WHERE nombre = 'Técnico'),
    14.6350,
    -90.5060,
    ST_SetSRID(ST_MakePoint(-90.5060, 14.6350), 4326)::geography,
    'activo'
);

INSERT INTO actividades
(punto_id, tipo, descripcion, responsable)
VALUES
(
    1,
    'Visita',
    'Se realizó visita inicial para validar ubicación y datos del punto.',
    'Administrador'
),
(
    2,
    'Inspección',
    'Se verificó información turística y ubicación geográfica.',
    'Administrador'
),
(
    4,
    'Mantenimiento',
    'Se registró revisión preventiva del punto de servicio.',
    'Técnico de campo'
);