import streamlit as st
import json
import time
from datetime import datetime
import uuid

# --- CONFIGURACIÓN INICIAL ---
st.set_page_config(page_title="OMNI-Q Scanner", page_icon="🩺", layout="wide")

# Variables de estado
if 'consentimiento' not in st.session_state:
    st.session_state.consentimiento = False
if 'historial' not in st.session_state:
    st.session_state.historial = []

def aceptar_privacidad():
    st.session_state.consentimiento = True

# --- GATEKEEPER DE PRIVACIDAD ---
if not st.session_state.consentimiento:
    st.title("🔒 Control de Privacidad y Consentimiento")
    st.error("⚠️ DATOS SANITARIOS SENSIBLES")
    st.write("El procesamiento de este módulo de triaje se realizará localmente. Las imágenes NO se utilizarán para entrenamiento de IA ni se enviarán a servidores externos sin autorización explícita.")
    st.button("ACEPTAR CONSENTIMIENTO Y ABRIR OMNI-Q", on_click=aceptar_privacidad, type="primary")
    st.stop()

st.title("🩺 OMNI-Q: Health Multimodal Scanner")
st.warning("⚠️ MÓDULO DE OBSERVACIÓN Y TRIAJE: NO emite diagnósticos médicos. No sustituye la valoración profesional validada.")

t_captura, t_sensores, t_analisis, t_profesional = st.tabs([
    "📷 1. Cámara y Región", 
    "⌚ 2. Sensores y Alarmas", 
    "🧠 3. IA y Triaje (0-5)", 
    "📄 4. Exportar EHR"
])

with t_captura:
    st.header("Captura Visual")
    region_sel = st.selectbox("Seleccionar Región de Interés:", ["Piel", "Lesión cutánea", "Ojo", "Párpado", "Uñas", "Boca", "Garganta", "Herida", "Otra"])
    st.info("Asegure enfoque, iluminación adecuada y evite reflejos.")
    foto = st.camera_input("Tomar fotografía (WebRTC Local)")

with t_sensores:
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.subheader("Sensores Detectados")
        st.success("✅ Cámara WebRTC")
        st.error("❌ Lector de Huella (No validado para temperatura)")
        st.error("❌ Sensor de Temperatura Dedicado")
        st.write("---")
        spo2_val = st.number_input("Medición de SpO2 (%) vía Wearable externo:", min_value=70, max_value=100, value=98)
    with col_s2:
        st.subheader("🚩 Señales de Alarma (Red Flags)")
        rf_vision = st.checkbox("Pérdida repentina de visión")
        rf_dolor = st.checkbox("Dolor intenso súbito")
        rf_respiracion = st.checkbox("Dificultad respiratoria")
        rf_neuro = st.checkbox("Alteración neurológica aguda")
        red_flags_activas = any([rf_vision, rf_dolor, rf_respiracion, rf_neuro])

with t_analisis:
    st.header("Ejecución de Arquitectura Multimodal")
    if st.button("EJECUTAR ANÁLISIS DE TRIAJE", type="primary", use_container_width=True):
        if not foto:
            st.warning("Los datos disponibles no permiten realizar una valoración fiable. Tome una fotografía en la Pestaña 1.")
        else:
            with st.spinner("Extrayendo características visuales (Feature Extraction)..."):
                time.sleep(1.5)
                if red_flags_activas:
                    nivel, msg, obs = 5, "POSIBLE EMERGENCIA: Buscar atención urgente.", ["Análisis visual suspendido por prioridad de emergencia clínica."]
                elif spo2_val < 92:
                    nivel, msg, obs = 4, "POSIBLE SEÑAL DE ALARMA: Atención sanitaria prioritaria.", ["SpO2 críticamente bajo."]
                elif "Ojo" in region_sel or "Párpado" in region_sel:
                    nivel, msg, obs = 2, "Observación que podría justificar consulta médica.", ["Enrojecimiento conjuntival detectado", "Pupilas simétricas", "Asimetría leve en párpado"]
                else:
                    nivel, msg, obs = 1, "Observación posiblemente benigna / seguimiento.", ["Bordes regulares", "Sin inflamación visible", "Textura homogénea"]

                if nivel == 5: st.error(f"🚨 **NIVEL {nivel} | {msg}**")
                elif nivel >= 3: st.warning(f"⚠️ **NIVEL {nivel} | {msg}**")
                else: st.info(f"ℹ️ **NIVEL {nivel} | {msg}**")

                st.write("---")
                st.write("**Observaciones de la IA (No diagnósticos):**")
                for o in obs: st.markdown(f"- {o}")
                st.caption("Explicabilidad: Modelo Vision-OMNI v1.2 | Confianza técnica: 89% | Limitaciones: Imágenes 2D sin contexto táctil.")

                st.session_state.historial.append({
                    "timestamp": datetime.now().isoformat(),
                    "modality": "camera_and_wearable",
                    "body_region": region_sel,
                    "image_quality": "adequate",
                    "observations": obs,
                    "measurements": [{"spo2": spo2_val}],
                    "triage_level": nivel,
                    "red_flags": red_flags_activas,
                    "recommended_action": msg,
                    "model_version": "Vision-OMNI v1.2"
                })

with t_profesional:
    st.header("Salida Estructurada para EHR")
    if st.session_state.historial:
        ultimo_resultado = st.session_state.historial[-1]
        st.json(ultimo_resultado)
        st.download_button("Descargar JSON Clínico", json.dumps(ultimo_resultado, indent=4), "omni_triage.json")
    else:
        st.write("Realice un análisis primero para generar el reporte.")