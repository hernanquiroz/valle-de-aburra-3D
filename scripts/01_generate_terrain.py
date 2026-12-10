# scripts/01_generate_terrain.py
import os
import requests
import numpy as np
import rasterio
from stl import mesh

# --- 1. CONFIGURACIÓN ---
# Reemplaza con tu API Key de Tessadem
API_KEY = "TU_API_KEY_AQUI"

# Bounding Box del Valle de Aburrá (Sur, Oeste, Norte, Este)
S, W, N, E = 6.04, -75.68, 6.48, -75.32
LOCATIONS_PARAM = f"{S},{W}|{N},{E}"

# Parámetros de la solicitud (resolución y formato)
ROWS, COLS = 128, 128
OUTPUT_GEOTIFF = "../data/valle_aburra_dem.tif"
OUTPUT_STL = "../data/valle_aburra_terreno.stl"

# Parámetros de escalado para la maqueta
EXAGERACION_VERTICAL = 2.0  # Aumenta para resaltar el relieve
ALTURA_MAXIMA_MM = 80.0      # Altura deseada para las montañas más altas

# --- 2. DESCARGA DEL DEM ---
print("1. Descargando datos de elevación desde Tessadem...")
url = (
    f"https://tessadem.com/api/elevation?"
    f"key={API_KEY}&mode=area&format=geotiff"
    f"&rows={ROWS}&columns={COLS}&locations={LOCATIONS_PARAM}"
)

response = requests.get(url)
if response.status_code == 200:
    # Asegurarse de que el directorio de datos exista
    os.makedirs(os.path.dirname(OUTPUT_GEOTIFF), exist_ok=True)
    with open(OUTPUT_GEOTIFF, "wb") as f:
        f.write(response.content)
    print(f"   ✅ GeoTIFF guardado en '{OUTPUT_GEOTIFF}'")
else:
    print(f"   ❌ Error en la solicitud: {response.status_code}")
    print(response.text)
    exit()

# --- 3. LECTURA Y PROCESAMIENTO DEL DEM ---
print("2. Procesando el GeoTIFF...")
with rasterio.open(OUTPUT_GEOTIFF) as src:
    elevacion = src.read(1)  # Lee la primera banda (alturas)

# Rellena posibles valores nulos con el mínimo de elevación
elevacion = np.nan_to_num(elevacion, nan=np.nanmin(elevacion))

# --- 4. ESCALADO PARA LA MAQUETA ---
# Normaliza las alturas y aplica la exageración vertical
elevacion_normalizada = (elevacion / np.max(elevacion)) * (ALTURA_MAXIMA_MM / EXAGERACION_VERTICAL)

# --- 5. CREACIÓN DE LA MALLA DE TRIÁNGULOS (STL) ---
print("3. Generando la malla 3D (STL)...")
filas, columnas = elevacion_normalizada.shape
vertices = []
caras = []

# 5.1. Crear los vértices (x, y, z)
for i in range(filas):
    for j in range(columnas):
        # La escala horizontal se deja en 1 unidad por píxel (ajustable)
        vertices.append([j, i, elevacion_normalizada[i, j]])

# 5.2. Crear las caras (dos triángulos por cada celda de la cuadrícula)
for i in range(filas - 1):
    for j in range(columnas - 1):
        v1 = i * columnas + j
        v2 = v1 + 1
        v3 = v1 + columnas
        v4 = v3 + 1
        caras.append([v1, v2, v3])  # Primer triángulo
        caras.append([v2, v4, v3])  # Segundo triángulo

# 5.3. Construir y guardar el archivo STL
modelo = mesh.Mesh(np.zeros(len(caras), dtype=mesh.Mesh.dtype))
for i, f in enumerate(caras):
    for j in range(3):
        modelo.vectors[i][j] = vertices[f[j]]

modelo.save(OUTPUT_STL)
print(f"   ✅ Archivo STL del terreno generado en '{OUTPUT_STL}'")
