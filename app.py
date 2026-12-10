# app.py
import streamlit as st
import os
from streamlit_stl import stl_from_file

# --- 1. Configuración de la página ---
st.set_page_config(
    page_title="Visor 3D - Valle de Aburrá",
    page_icon="🏔️",
    layout="wide"
)

# --- 2. Definir la ruta al archivo STL ---
# Asegúrate de que la ruta sea correcta en tu proyecto.
# Si el archivo está en la carpeta 'data/', la ruta sería 'data/valle_aburra_terreno.stl'
STL_FILE_PATH = "data/valle_aburra_terreno.stl"

st.title("🏔️ Visualizador 3D del Valle de Aburrá")
st.markdown("""
Esta aplicación muestra la maqueta 3D del relieve del Valle de Aburrá, generada a partir de datos de elevación reales.
Puedes interactuar con el modelo y descargar el archivo STL para imprimirlo en 3D.
""")

# --- 3. Comprobar si el archivo existe ---
if not os.path.exists(STL_FILE_PATH):
    st.error(f"No se encontró el archivo en la ruta: `{STL_FILE_PATH}`")
    st.info("Por favor, ejecuta primero el script `01_generate_terrain.py` para generar el archivo STL.")
else:
    # --- 4. Crear columnas para organizar la vista ---
    col_visor, col_info = st.columns([3, 1])

    with col_visor:
        st.subheader("Vista previa interactiva")
        # Visualizar el STL usando el componente streamlit-stl
        # Consulta la documentación para ver todos los parámetros disponibles:
        # https://github.com/Lucandia/streamlit_stl
        stl_from_file(
            file_path=STL_FILE_PATH,
            color='#8B5A2B',  # Un tono café/terroso para el relieve
            material='material',
            auto_rotate=True,
            opacity=0.9,
            height=600,
            key='stl_viewer'
        )

    with col_info:
        st.subheader("Descargar el modelo")
        st.markdown("""
        Haz clic en el botón para descargar el archivo **STL** de la maqueta.
        Este archivo es el que puedes abrir en tu programa de laminación (Cura, PrusaSlicer, etc.) para imprimir en 3D.
        """)
        
        # Abrir el archivo en modo binario y crear el botón de descarga
        with open(STL_FILE_PATH, "rb") as f:
            st.download_button(
                label="⬇️ Descargar STL del Terreno",
                data=f,
                file_name="valle_aburra_terreno.stl",
                mime="application/octet-stream"  # MIME type para archivos binarios
            )
        
        st.divider()
        st.caption("""
        **Nota:** El archivo STL generado es una superficie. Para imprimirlo como una pieza sólida, asegúrate de activar la opción de "hacer sólido" en tu laminador.
        """)
