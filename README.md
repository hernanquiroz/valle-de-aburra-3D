# 🏔️ Valle de Aburrá 3D — Maqueta topográfica imprimible

Genera una **maqueta 3D imprimible del Valle de Aburrá (Antioquia, Colombia)** a partir de datos de elevación reales, dividida en secciones tipo rompecabezas para imprimir en cualquier impresora 3D de cama pequeña.

Incluye un **visor interactivo en Streamlit** para previsualizar el modelo y descargarlo con un clic.

![Estado](https://img.shields.io/badge/estado-en%20desarrollo-yellow)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![OpenSCAD](https://img.shields.io/badge/OpenSCAD-2021.01%2B-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40%2B-red)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

---

## 📖 Descripción

Este proyecto descarga un **Modelo Digital de Elevación (DEM)** del Valle de Aburrá usando la [API de Tessadem](https://tessadem.com/api), lo convierte en una **malla 3D en formato STL** mediante Python y luego lo **corta en piezas ensamblables tipo rompecabezas** con OpenSCAD y la librería [BOSL2](https://github.com/BelfrySCAD/BOSL2).

El resultado son varias piezas STL que, al imprimirlas y unirlas, forman una maqueta física del valle, con sus montañas, el cauce del río Medellín y los 10 municipios del área metropolitana.

Además, incluye una **aplicación de Streamlit** (`app.py`) que permite visualizar el modelo 3D en el navegador y descargarlo con un solo clic.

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

```
valle-aburra-3d/
├── data/                       # Datos generados (ignorados por Git)
│   └── .gitkeep
├── scripts/
│   ├── 01_generate_terrain.py  # Descarga DEM + genera STL del terreno
│   └── 02_cut_puzzle.scad      # Corta el STL en piezas de rompecabezas
├── app.py                      # Visor interactivo en Streamlit
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Requisitos

### Software
- **Python 3.10+** ([descargar](https://www.python.org/downloads/))
- **OpenSCAD 2021.01+** ([descargar](https://openscad.org/downloads.html))
- **Librería BOSL2** ([descargar](https://github.com/BelfrySCAD/BOSL2) y copiar a la carpeta de librerías de OpenSCAD)
- **Laminador 3D** (Cura, PrusaSlicer, Orca, etc.)
- **Impresora 3D** (FDM o resina)
- Navegador web moderno (para el visor de Streamlit)

### API Key de Tessadem
Necesitas una **API key gratuita** de [Tessadem](https://tessadem.com/api). Regístrate, copia tu clave y guárdala en el script o en una variable de entorno (recomendado).

---

## 🚀 Instalación y uso

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/valle-aburra-3d.git
cd valle-aburra-3d
```

### 2. Crear y activar un entorno virtual
```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
# venv\Scripts\activate       # Windows
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

> Si `rasterio` falla al instalarse, prueba con:
> ```bash
> conda install -c conda-forge rasterio
> ```

### 4. Configurar tu API key
Edita `scripts/01_generate_terrain.py` y reemplaza:
```python
API_KEY = "TU_API_KEY_AQUI"
```
o exporta la clave como variable de entorno:
```bash
export TESSADEM_API_KEY="tu_clave_aqui"
```

### 5. Generar el terreno (STL)
```bash
cd scripts
python 01_generate_terrain.py
```
Esto generará:
- `data/valle_aburra_dem.tif` → Modelo Digital de Elevación.
- `data/valle_aburra_terreno.stl` → Malla 3D del terreno.

Vuelve a la raíz del proyecto antes de continuar:
```bash
cd ..
```

### 6. Visualizar la maqueta en Streamlit (opcional pero recomendado)
```bash
streamlit run app.py
```
Se abrirá automáticamente en tu navegador (por defecto `http://localhost:8501`). Desde ahí podrás:
- Ver el modelo 3D de forma interactiva (rotar, hacer zoom).
- **Descargar el archivo STL** con un botón.

Si el STL no existe todavía, la app mostrará un aviso amable indicándote que primero ejecutes el script del paso 5.

### 7. Cortar en piezas de rompecabezas
1. Abre `scripts/02_cut_puzzle.scad` en OpenSCAD.
2. Verifica que la ruta `STL_PATH` apunte correctamente al STL generado.
3. Pulsa **F6** para renderizar.
4. Exporta cada pieza como STL: `File → Export → Export as STL...`
5. Repite el proceso rotando la máscara de corte para generar las piezas restantes.

### 8. Imprimir y ensamblar
- Abre cada STL en tu laminador.
- Orientación recomendada: **superficie del terreno hacia arriba**.
- Imprime con relleno bajo (10–15 %) y sin soportes si es posible.
- Ensambla las piezas como un rompecabezas.

---

## 🖥️ Visor interactivo (Streamlit)

La aplicación `app.py` carga el STL generado y lo muestra con el componente [`streamlit-stl`](https://github.com/Lucandia/streamlit_stl), basado en Three.js. Incluye un botón de descarga para llevarte el archivo a tu laminador.

```bash
streamlit run app.py
```

Comportamiento esperado:

| Situación | Qué verás |
|-----------|-----------|
| El STL existe en `data/valle_aburra_terreno.stl` | Visor 3D interactivo + botón de descarga |
| El STL no existe aún | Mensaje de error con la instrucción de ejecutar `01_generate_terrain.py` |

### 🚀 Despliegue en Streamlit Community Cloud (opcional)

Si publicas este repo en Streamlit Cloud, ten en cuenta que **los scripts no se ejecutan automáticamente** al desplegar. La app arrancará sin encontrar el STL y mostrará el aviso. Tienes tres alternativas:

| Solución | Ventaja | Desventaja |
|----------|---------|------------|
| **A. Incluir el STL en el repo** (quitarlo del `.gitignore` o usar Git LFS) | Simple y funciona siempre | El repo pesa más |
| **B. Generar el STL al iniciar la app** con `@st.cache_data` | Repo ligero y reproducible | Consume la API key en cada arranque en frío |
| **C. Repo separado para el despliegue** con el STL ya versionado | Separa "producción" de "desarrollo" | Duplicación de archivos |

Para uso **local**, la configuración integrada (un solo repo, como está) es suficiente y no requiere ajustes.

---

## 🔧 Parámetros ajustables

| Parámetro | Archivo | Descripción | Valor por defecto |
|-----------|---------|-------------|-------------------|
| `API_KEY` | `01_generate_terrain.py` | Clave personal de Tessadem | `"TU_API_KEY_AQUI"` |
| `S, W, N, E` | `01_generate_terrain.py` | Bounding box del área | `6.04, -75.68, 6.48, -75.32` |
| `ROWS, COLS` | `01_generate_terrain.py` | Resolución del DEM (máx. 16.384 celdas) | `128, 128` |
| `EXAGERACION_VERTICAL` | `01_generate_terrain.py` | Cuánto exagerar la altura del relieve | `2.0` |
| `ALTURA_MAXIMA_MM` | `01_generate_terrain.py` | Altura de las cimas en la maqueta | `80.0` |
| `cutsize` | `02_cut_puzzle.scad` | Tamaño de las pestañas del rompecabezas | `15` |
| `$slop` | `02_cut_puzzle.scad` | Holgura de ensamble (calibrar por impresora) | `0.15` |

---

## 💡 Consejos prácticos

- **Exageración vertical**: El Valle de Aburrá es muy alargado y poco ancho. Usa `EXAGERACION_VERTICAL` entre **1.5 y 3.0** para que las montañas se aprecien bien.
- **Holgura (`$slop`)**: Empieza con `0.15 mm`. Si las piezas no encajan, aumenta de a `0.05 mm`. Si quedan flojas, disminuye.
- **Impresión de prueba**: Imprime primero **una sola pieza pequeña** para verificar la holgura antes de imprimir todo.
- **Resolución del DEM**: `128×128` es suficiente para una maqueta de ~30 cm. Para más detalle, usa `256×256`, pero recuerda el límite de **16.384 celdas** por solicitud de la API.
- **Base sólida**: El STL generado es una superficie abierta. Para imprimirla como pieza sólida, extruye el modelo hacia abajo en OpenSCAD (`linear_extrude`) o en tu laminador usando la opción de "hacer sólido".
- **Visor online rápido**: Si no quieres levantar Streamlit solo para revisar el STL, puedes arrastrarlo en [viewstl.com](https://www.viewstl.com/).

---

## 🧩 Estado del proyecto

- [x] Script de descarga del DEM desde la API
- [x] Generación del STL del terreno en Python
- [x] Script de corte tipo rompecabezas en OpenSCAD
- [x] Visor interactivo en Streamlit con botón de descarga
- [ ] Automatización del corte en múltiples piezas (en progreso)
- [ ] Añadir base sólida y soporte para losa base
- [ ] Inclusión de marcadores para municipios
- [ ] Modelo del río Medellín como geometría independiente
- [ ] Generación automática del STL al iniciar la app (opción B del despliegue)

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si mejoras el código, calibrás parámetros o agregás nuevas funcionalidades (por ejemplo, un script que genere la base sólida automáticamente), abre un *pull request* o crea un *issue*.

Antes de enviar un PR:
1. Verifica que `app.py` sigue funcionando con el STL generado.
2. No subas archivos `.tif` ni `.stl` al repositorio (están en el `.gitignore`).
3. Documenta cualquier nuevo parámetro en la tabla de "Parámetros ajustables".

---

## 📜 Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Puedes usarlo, modificarlo y compartirlo libremente, dando el crédito correspondiente.

---

## 🙏 Créditos

- Datos de elevación: [Tessadem API](https://tessadem.com/api)
- Librería de corte: [BOSL2](https://github.com/BelfrySCAD/BOSL2)
- Visor 3D en Streamlit: [streamlit-stl](https://github.com/Lucandia/streamlit_stl)
- Inspiración: proyectos de código abierto como [TouchTerrain](https://touchterrain.geol.iastate.edu/) y [satprint](https://github.com/MrNovack/satprint)
