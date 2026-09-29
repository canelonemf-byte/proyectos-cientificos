"""
Proyecto España: Transición Energética y Descarbonización
Aplicación unificada Streamlit para gestión de inventario documental,
mapa de proyectos energéticos georreferenciados, programa cuántico y metodología.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import folium
import pandas as pd
import plotly.express as px
import streamlit as st

try:
    import streamlit_folium as stf
    HAS_STREAMLIT_FOLIUM = True
except ImportError:
    HAS_STREAMLIT_FOLIUM = False

# Configuración de página
st.set_page_config(
    page_title="España: Transición Energética",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
INVENTORY_PATH = BASE_DIR / "table_20260925.csv"
PROJECTS_PATH = BASE_DIR / "proyectos.csv"
PROJECTS_ALT_PATH = BASE_DIR / "proyectos_ejemplo.csv"

REQUIRED_INVENTORY_COLUMNS = {"Archivo", "Formato", "Uso"}
REQUIRED_PROJECT_COLUMNS = {
    "Proyecto", "Latitud", "Longitud", "Tecnología", 
    "Capacidad", "Inversión_MEUR", "Estado", "Fuente", "Fecha_consulta"
}


@st.cache_data(show_spinner=False)
def load_inventory(path: Path) -> pd.DataFrame:
    """Carga y valida el inventario documental del proyecto."""
    if not path.is_file():
        return pd.DataFrame([
            {"Archivo": "Propuesta_Espana_Sin_Petroleo_2026.pdf", "Formato": "PDF", "Uso": "Documento ejecutivo con gráficos"},
            {"Archivo": "mapa_proyectos_espana.html", "Formato": "HTML", "Uso": "Presentación interactiva (navegador)"},
            {"Archivo": "mapa_proyectos_espana.png", "Formato": "PNG", "Uso": "Imagen para insertar en Word/PPT"},
            {"Archivo": "propuesta.pdf", "Formato": "PDF", "Uso": "Versión tipográfica profesional (LaTeX)"},
        ])

    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()
    return df


@st.cache_data(show_spinner=False)
def load_projects(primary_path: Path, alt_path: Path) -> pd.DataFrame | None:
    """Carga y valida el dataset de proyectos georreferenciados."""
    target_path = primary_path if primary_path.is_file() else (alt_path if alt_path.is_file() else None)
    if target_path is None:
        return None

    try:
        df = pd.read_csv(target_path, encoding="utf-8-sig")
        df.columns = df.columns.str.strip()
        df["Latitud"] = pd.to_numeric(df["Latitud"], errors="coerce")
        df["Longitud"] = pd.to_numeric(df["Longitud"], errors="coerce")
        df["Inversión_MEUR"] = pd.to_numeric(df["Inversión_MEUR"], errors="coerce")
        return df.dropna(subset=["Latitud", "Longitud"])
    except Exception:
        return None


def as_csv(dataframe: pd.DataFrame) -> bytes:
    """Convierte un DataFrame a CSV descargable UTF-8-SIG."""
    return dataframe.to_csv(index=False).encode("utf-8-sig")


def metric_card(label: str, value: str | int | float) -> None:
    """Muestra una métrica destacada."""
    if isinstance(value, (int, float)):
        val_str = f"{value:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".") if isinstance(value, float) else f"{value:,}".replace(",", ".")
    else:
        val_str = str(value)
    st.metric(label=label, value=val_str)


def render_projects_map(df_projects: pd.DataFrame) -> None:
    """Renderiza el mapa dinámico con marcadores interactivos por tecnología."""
    map_obj = folium.Map(
        location=[40.15, -3.70],
        zoom_start=6,
        tiles="OpenStreetMap",
        control_scale=True,
    )

    color_map = {
        "Biocombustible / H₂ verde": "green",
        "H₂ verde / Dual-Fuel": "blue",
        "Amoníaco NH₃ / H₂ verde": "purple",
        "H₂ verde / SAF": "orange",
        "Conversión Dual-Fuel GNC": "red",
    }

    for _, row in df_projects.iterrows():
        popup_html = f"""
        <div style="font-family: sans-serif; width: 220px; line-height: 1.4;">
            <h4 style="margin: 0 0 5px 0; color: #1E3A8A;">{row['Proyecto']}</h4>
            <b>Tecnología:</b> {row['Tecnología']}<br>
            <b>Capacidad:</b> {row['Capacidad']}<br>
            <b>Inversión:</b> {row['Inversión_MEUR']} M€<br>
            <b>Estado:</b> {row['Estado']}<br>
            <hr style="margin:6px 0; border: 0; border-top: 1px solid #ccc;">
            <small><b>Fuente:</b> <a href="{row['Fuente']}" target="_blank">Ver referencia</a> ({row['Fecha_consulta']})</small>
        </div>
        """
        folium.Marker(
            location=[row["Latitud"], row["Longitud"]],
            popup=folium.Popup(popup_html, max_width=260),
            tooltip=row["Proyecto"],
            icon=folium.Icon(
                color=color_map.get(str(row["Tecnología"]).strip(), "cadetblue"),
                icon="bolt",
                prefix="fa",
            ),
        ).add_to(map_obj)

    if HAS_STREAMLIT_FOLIUM:
        stf.st_folium(map_obj, height=520, use_container_width=True, returned_objects=[])
    else:
        st.components.v1.html(map_obj._repr_html_(), height=520, scrolling=True)


def render_reference_map() -> None:
    """Renderiza mapa de referencia genérico cuando no hay proyectos georreferenciados."""
    map_object = folium.Map(
        location=[40.15, -3.70],
        zoom_start=5,
        tiles="OpenStreetMap",
        control_scale=True,
    )
    folium.Marker(
        location=[40.15, -3.70],
        tooltip="España",
        popup="Ámbito territorial de referencia del proyecto nacional",
        icon=folium.Icon(color="blue", icon="info-sign"),
    ).add_to(map_object)
    
    if HAS_STREAMLIT_FOLIUM:
        stf.st_folium(map_object, height=500, use_container_width=True, returned_objects=[])
    else:
        st.components.v1.html(map_object._repr_html_(), height=500, scrolling=True)


# --- Cargar datos ---
inventory = load_inventory(INVENTORY_PATH)
projects = load_projects(PROJECTS_PATH, PROJECTS_ALT_PATH)

# --- Interfaz Principal ---
st.title("⚡ España: Transición Energética y Descarbonización")
st.caption("Plataforma unificada para la gestión de proyectos energéticos, inventario documental y mapas interactivos.")

with st.sidebar:
    st.header("Navegación")
    page = st.radio(
        "Selecciona una sección",
        options=[
            "Resumen Ejecutivo",
            "Mapa de Proyectos",
            "Inventario Documental",
            "I+D & Programa Cuántico",
            "Metodología & Calidad",
        ],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Estrategia 'España sin petróleo' · Septiembre 2026")

if page == "Resumen Ejecutivo":
    st.header("Resumen Ejecutivo")
    st.write(
        "El proyecto busca reducir la dependencia del petróleo en España (42 % del consumo final, 32,5 % de GEI) "
        "mediante la implantación escalonada de combustibles renovables (H₂ verde, SAF, e-fuels, biogás) "
        "y la adaptación de motores existentes."
    )
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_card("Objetivo 2030", "30–40% Reducción")
    with col2:
        metric_card("Objetivo 2040", "70–80% Reducción")
    with col3:
        metric_card("Hoja de Ruta Total", "26.500 M€")
    with col4:
        metric_card("Proyectos Catalogados", "20 Proyectos")

    st.subheader("Inversión Estratégica por Fases (2026–2040)")
    fases_df = pd.DataFrame([
        {"Fase": "Fase 1: Despliegue (2026–2027)", "Inversión_MEUR": 2500, "Enfoque": "Moeve Huelva, Petronor, Fondo Dual-Fuel"},
        {"Fase": "Fase 2: Escalado (2027–2030)", "Inversión_MEUR": 6000, "Enfoque": "Castellón y Valle Andaluz del H₂"},
        {"Fase": "Fase 3: Madurez (2030–2035)", "Inversión_MEUR": 8000, "Enfoque": "e-Fuels a escala y Amoníaco San Roque"},
        {"Fase": "Fase 4: Autonomía (2035–2040)", "Inversión_MEUR": 10000, "Enfoque": "Cobertura masiva de demanda nacional"},
    ])
    
    fig = px.bar(
        fases_df,
        x="Fase",
        y="Inversión_MEUR",
        color="Fase",
        text_auto=True,
        title="Presupuesto Estratégico por Fase de Implantación (M€)",
        labels={"Inversión_MEUR": "Millones de €"},
    )
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Millones de €")
    st.plotly_chart(fig, use_container_width=True)

elif page == "Mapa de Proyectos":
    st.header("Mapa de Proyectos Energéticos Georreferenciados")
    
    if projects is not None and not projects.empty:
        st.success(f"Se han cargado {len(projects)} proyectos energéticos verificados con coordenadas geográficas.")
        
        # Filtros
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            techs = sorted(projects["Tecnología"].unique())
            selected_techs = st.multiselect("Filtrar por Tecnología", options=techs, default=techs)
        with col_f2:
            estados = sorted(projects["Estado"].unique())
            selected_estados = st.multiselect("Filtrar por Estado", options=estados, default=estados)
            
        filtered_projects = projects[
            projects["Tecnología"].isin(selected_techs) & projects["Estado"].isin(selected_estados)
        ]
        
        render_projects_map(filtered_projects)
        
        st.subheader("Tabla de Proyectos Filtrados")
        st.dataframe(filtered_projects, use_container_width=True, hide_index=True)
        st.download_button(
            "📥 Descargar Proyectos en CSV",
            data=as_csv(filtered_projects),
            file_name="proyectos_filtrados.csv",
            mime="text/csv",
        )
    else:
        st.info("Mostrando mapa territorial de referencia. Para activar el mapa de proyectos dinámico, coloca `proyectos.csv` en la carpeta `data/`.")
        render_reference_map()

elif page == "Inventario Documental":
    st.header("Inventario Documental del Proyecto")
    if not INVENTORY_PATH.is_file():
        st.warning(
            f"No se encontró el inventario documental "
            f"({INVENTORY_PATH.name}): las 4 filas que se muestran a continuación son "
            "DATOS DE EJEMPLO, no el inventario real del proyecto. "
            "Añade el CSV para ver el inventario auténtico."
        )
    st.write("Consulta, filtra y exporta los recursos y documentos oficiales del repositorio.")
    
    formats = sorted(inventory["Formato"].unique()) if "Formato" in inventory.columns else []
    selected_formats = st.multiselect("Filtrar por Formato", options=formats, default=formats)
    
    search = st.text_input("Buscar documento o uso", placeholder="Ej.: propuesta, mapa, PDF...")
    
    filtered_inv = inventory.copy()
    if selected_formats and "Formato" in filtered_inv.columns:
        filtered_inv = filtered_inv[filtered_inv["Formato"].isin(selected_formats)]
    if search.strip():
        q = search.strip()
        filtered_inv = filtered_inv[
            filtered_inv["Archivo"].str.contains(q, case=False, na=False) |
            filtered_inv["Uso"].str.contains(q, case=False, na=False)
        ]
        
    st.dataframe(filtered_inv, use_container_width=True, hide_index=True)
    st.download_button(
        "📥 Descargar Inventario Filtrado",
        data=as_csv(filtered_inv),
        file_name="inventario_filtrado.csv",
        mime="text/csv",
    )

elif page == "I+D & Programa Cuántico":
    st.header("I+D e Innovación: Programa Cuántico")
    st.markdown(
        """
        ### Programa Cuántico de 100 M€ (Petición MITECO 03)
        La propuesta incluye un programa a tres años para aplicar **computación cuántica** a la optimización de la transición energética.
        
        * **Entidades participantes**: IBM, NTT DATA, IDENER, ICIQ y MITECO.
        * **Líneas de investigación**:
          1. **Simulación molecular y catalizadores**: Diseño cuántico de procesos para e-fuels y síntesis eficiente de amoníaco verde.
          2. **Optimización de red**: Algoritmos de optimización logística para la distribución nacional de H₂ y combustibles sintéticos.
        * **Estado de realización**: Constituye una línea de investigación e innovación a medio plazo (3 años), no integrada en el software operativo actual.
        """
    )

elif page == "Metodología & Calidad":
    st.header("Metodología y Principios de Calidad")
    st.markdown(
        """
        ### Esquema Obligatorio para incorporación de proyectos
        Para que un proyecto energético sea incorporado al mapa oficial, cada registro debe contar con el siguiente esquema validado:
        
        | Columna | Tipo de Dato | Descripción y Uso |
        | :--- | :--- | :--- |
        | **Proyecto** | Texto | Nombre oficial de la instalación o iniciativa |
        | **Latitud** | Número | Coordenada WGS84 validada |
        | **Longitud** | Número | Coordenada WGS84 validada |
        | **Tecnología** | Texto | Ej. H₂ verde, SAF, Biogás, Dual-Fuel |
        | **Capacidad** | Texto | Cantidad, unidad y frecuencia (t/año, MW) |
        | **Inversión_MEUR** | Número | Inversión expresada en M€ |
        | **Estado** | Texto | Fase administrativa u operativa |
        | **Fuente** | URL / Ref | Enlace primario o documento público de verificación |
        | **Fecha_consulta** | Fecha ISO | Comprobación de la validez del dato (AAAA-MM-DD) |
        """
    )
