# 🏔️ Valle de Aburrá 3D — Maqueta topográfica imprimible

Genera una **maqueta 3D imprimible del Valle de Aburrá (Antioquia, Colombia)** a partir de datos de elevación reales, dividida en secciones tipo rompecabezas para imprimir en cualquier impresora 3D de cama pequeña.

![Estado](https://img.shields.io/badge/estado-en%20desarrollo-yellow)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![OpenSCAD](https://img.shields.io/badge/OpenSCAD-2021.01%2B-orange)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

---

## 📖 Descripción

Este proyecto descarga un **Modelo Digital de Elevación (DEM)** del Valle de Aburrá usando la [API de Tessadem](https://tessadem.com/api), lo convierte en una **malla 3D en formato STL** mediante Python y luego lo **corta en piezas ensamblables tipo rompecabezas** con OpenSCAD y la librería [BOSL2](https://github.com/BelfrySCAD/BOSL2).

El resultado son varias piezas STL que, al imprimirlas y unirlas, forman una maqueta física del valle, con sus montañas, el cauce del río Medellín y los 10 municipios del área metropolitana.

---

## 🗺️ Cobertura geográfica

| Parámetro | Valor |
|-----------|-------|
| **Latitud Sur** | 6.04 |
| **Longitud Oeste** | -75.68 |
| **Latitud Norte** | 6.48 |
| **Longitud Este** | -75.32 |
| **Longitud aproximada del valle** | 60 km |
| **Ancho aproximado** | 6–10 km |
| **Rango altitudinal** | 1.300 – 2.800 m s. n. m. |

**Municipios incluidos** (de sur a norte): Caldas, La Estrella, Sabaneta, Itagüí, Envigado, Medellín, Bello, Copacabana, Girardota y Barbosa.

---

## 📂 Estructura del repositorio
