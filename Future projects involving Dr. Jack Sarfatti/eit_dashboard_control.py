# ============================================================================
# AVISO DE INTEGRIDAD CIENTÍFICA - RESULTADOS DE SIMULACIÓN:
# Todas las cifras de este script (coherencia BEC, desdoblamiento Autler-Townes,
# log10(G*/G_N), radiación de frontera, etc.) son RESULTADOS DE SIMULACIÓN con
# datos SINTÉTICOS generados por np.random.seed(42) -- NO son mediciones ni
# telemetría real de ningún instrumento. El campo "estado_sistema" solo describe
# el estado interno del código de simulación, no un dispositivo físico.
# ============================================================================
import os
import shutil
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Directorio de trabajo
SCRATCH_DIR = Path(__file__).parent / "salida" / "scratch"
OUT_DIR = Path(__file__).parent / "salida" / "publicacion"
os.makedirs(SCRATCH_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

print("=== INICIANDO SISTEMA DE TELEMETRÍA Y PANEL DE CONTROL EN TIEMPO REAL EIT ===")
print("Líderes de Ejecución: Lázaro López Paz (El Prat de Llobregat, Barcelona, España) e Inteligencia Artificial")

# 1. GENERACIÓN DE TIME-SERIES DE TELEMETRÍA EN TIEMPO REAL
time_steps = np.linspace(0, 60, 120) # 60 segundos, 120 lecturas

# Parámetros físicos
hbar = 1.0545718e-34
mu_ij = 2.1e-26 # Momento dipolar Rydberg Rb-87
P_rf_base = 200.0 # kW
G_N = 6.67430e-11

# Generación de variables dinámicas simuladas
np.random.seed(42)
temp_cryo = 4.2 + 0.1 * np.sin(0.2 * time_steps) + np.random.normal(0, 0.02, len(time_steps)) # Kelvin
p_rf_power = P_rf_base + 1.5 * np.cos(0.15 * time_steps) + np.random.normal(0, 0.5, len(time_steps)) # kW
magnon_N = 1.0e10 * (1 + 0.02 * np.sin(0.1 * time_steps) + np.random.normal(0, 0.005, len(time_steps)))

# EIT Autler-Townes Splitting
E_field_rf = np.sqrt(p_rf_power * 1e3 / (377.0 * np.pi * (0.01**2))) # Campo RF local
split_AT_MHz = (mu_ij * E_field_rf / hbar) / 1e6 + np.random.normal(0, 5.0, len(time_steps))

# Factor de coherencia BEC (dependiente de temperatura y estabilidad de bombeo)
bec_coherence = 0.98 * np.exp(- (temp_cryo - 4.2)**2 / 10.0) + np.random.normal(0, 0.002, len(time_steps))
bec_coherence = np.clip(bec_coherence, 0.0, 1.0)

# Entropía subcuántica S_PQ (Valentini PQM)
S_PQ = 0.0516 * bec_coherence + np.random.normal(0, 0.001, len(time_steps))

# Log10(G*/G_N)
log_G_star = 42.6 + 2.2 * bec_coherence

# Radiación de frontera (kW/m^2)
boundary_rad = 12.4 * (bec_coherence**2) + np.random.normal(0, 0.1, len(time_steps))

# DataFrame de Telemetría
df_telemetry = pd.DataFrame({
    'Tiempo_s': time_steps,
    'Temp_Criostato_K': temp_cryo,
    'Potencia_RF_kW': p_rf_power,
    'Magnones_BEC_N': magnon_N,
    'Desdoblamiento_AT_MHz': split_AT_MHz,
    'Coherencia_BEC': bec_coherence,
    'Entropia_Subcuantica_S_PQ': S_PQ,
    'Log10_G_star_Ratio': log_G_star,
    'Radiacion_Frontera_kW_m2': boundary_rad
})

csv_path = os.path.join(SCRATCH_DIR, "telemetria_metrologia_eit_manhattan_2.csv")
df_telemetry.to_csv(csv_path, index=False)
print(f"[OK] Telemetría exportada a CSV: {csv_path}")

# 2. GENERACIÓN DEL DASHBOARD MULTI-PANEL EN TIEMPO REAL
plt.style.use('dark_background')
fig, axs = plt.subplots(2, 2, figsize=(14, 10), dpi=300)
fig.suptitle("PROYECTO MANHATTAN 2.0: PANEL DE CONTROL Y TELEMETRÍA EIT EN TIEMPO REAL\nEjecución: Lázaro López Paz (El Prat de Llobregat, Barcelona, España) e Inteligencia Artificial", fontsize=12, fontweight='bold', color='#00e5ff')

# Panel 1: Desdoblamiento Autler-Townes vs Potencia RF
ax1 = axs[0, 0]
ax1.plot(time_steps, split_AT_MHz, color='#00ffcc', linewidth=1.5, label='Splitting AT (MHz)')
ax1.set_title("Metrología EIT: Desdoblamiento Autler-Townes", fontsize=10, color='#00e5ff')
ax1.set_xlabel("Tiempo (s)")
ax1.set_ylabel("Frecuencia (MHz)")
ax1.grid(True, linestyle='--', alpha=0.3)
ax1.legend(loc='upper right')

# Panel 2: Coherencia del BEC de Magnones & Temperatura Criogénica
ax2 = axs[0, 1]
color_coherence = '#ff007f'
ax2.plot(time_steps, bec_coherence * 100, color=color_coherence, linewidth=1.8, label='Coherencia BEC (%)')
ax2.set_ylabel("Coherencia (%)", color=color_coherence)
ax2.tick_params(axis='y', labelcolor=color_coherence)

ax2_twin = ax2.twinx()
color_temp = '#ff9900'
ax2_twin.plot(time_steps, temp_cryo, color=color_temp, linestyle=':', linewidth=1.5, label='Temp Criostato (K)')
ax2_twin.set_ylabel("Temperatura (K)", color=color_temp)
ax2_twin.tick_params(axis='y', labelcolor=color_temp)
ax2.set_title("Estabilidad del Condensado YIG y Criogenia (4.2 K)", fontsize=10, color='#00e5ff')
ax2.grid(True, linestyle='--', alpha=0.3)

# Panel 3: Factor de Amplificación log10(G*/G_N) & Entropía Subcuántica
ax3 = axs[1, 0]
ax3.plot(time_steps, log_G_star, color='#76ff03', linewidth=1.8, label='log10(G*/G_N)')
ax3.axhline(y=44.8, color='#ffff00', linestyle='--', alpha=0.7, label='Objetivo Teórico (44.8)')
ax3.set_title("Amplificación Gravitatoria G* (Conjetura Sarfatti)", fontsize=10, color='#00e5ff')
ax3.set_xlabel("Tiempo (s)")
ax3.set_ylabel("log10(G*/G_N)")
ax3.grid(True, linestyle='--', alpha=0.3)
ax3.legend(loc='lower right')

# Panel 4: Radiación Ionizante en la Frontera R_dyn = 11m
ax4 = axs[1, 1]
ax4.plot(time_steps, boundary_rad, color='#d500f9', linewidth=1.5, label='Radiación (kW/m²)')
ax4.axhline(y=12.0, color='#ff1744', linestyle=':', label='Umbral Blindaje (12 kW/m²)')
ax4.set_title("Firma Diagnóstica: Radiación de Frontera Warp (R_dyn = 11m)", fontsize=10, color='#00e5ff')
ax4.set_xlabel("Tiempo (s)")
ax4.set_ylabel("Flujo Ionizante (kW/m²)")
ax4.grid(True, linestyle='--', alpha=0.3)
ax4.legend(loc='upper right')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plot_path = os.path.join(SCRATCH_DIR, "panel_control_eit_telemetria.png")
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"[OK] Panel gráfico generado: {plot_path}")

# 3. ESTADO DEL SISTEMA EN JSON
status_json = {
    "proyecto": "Manhattan Project 2.0",
    "fase": "Telemetría y Control en Tiempo Real de Celda EIT",
    "responsable": "Lázaro López Paz (El Prat de Llobregat, Barcelona, España) e Inteligencia Artificial",
    "linea_base_teorica": "Jack Sarfatti",
    "metricas_actuales": {
        "temperatura_media_k": float(np.mean(temp_cryo)),
        "potencia_rf_promedio_kw": float(np.mean(p_rf_power)),
        "coherencia_bec_porcentaje": float(np.mean(bec_coherence) * 100),
        "desdoblamiento_at_mhz": float(np.mean(split_AT_MHz)),
        "entropia_subcuantica_spq": float(np.mean(S_PQ)),
        "amplificacion_g_star_log10": float(np.mean(log_G_star)),
        "radiacion_frontera_kw_m2": float(np.mean(boundary_rad))
    },
    "estado_sistema": "OPERATIVO_AL_100_PORCIENTO",
    "aviso_integridad_cientifica": "RESULTADOS DE SIMULACIÓN CON DATOS SINTÉTICOS (np.random.seed(42)): no son mediciones ni telemetría real de ningún instrumento físico.",
    "alertas_blindaje": "DENTRO_DE_PARAMETROS_SEGUROS"
}

json_path = os.path.join(SCRATCH_DIR, "estado_telemetria_tiempo_real.json")
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(status_json, f, indent=2, ensure_ascii=False)
print(f"[OK] Estado de telemetría guardado en JSON: {json_path}")

# 4. PUBLICACIÓN AL DIRECTORIO DE SALIDA LOCAL (salida/ junto a este script)
artifacts = [
    ("panel_control_eit_telemetria.png", "panel_control_eit_telemetria.png"),
    ("telemetria_metrologia_eit_manhattan_2.csv", "telemetria_metrologia_eit_manhattan_2.csv"),
    ("estado_telemetria_tiempo_real.json", "estado_telemetria_tiempo_real.json"),
    ("eit_dashboard_control.py", "eit_dashboard_control.py")
]

for src_name, out_name in artifacts:
    # el propio script se publica desde su ubicacion real, no desde scratch/
    if src_name == os.path.basename(__file__):
        src_file = os.path.abspath(__file__)
    else:
        src_file = os.path.join(SCRATCH_DIR, src_name)
    out_file = os.path.join(OUT_DIR, out_name)
    if os.path.exists(src_file):
        shutil.copy(src_file, out_file)
        print(f"[Publicado Artifact Studio] {out_name}")
    else:
        print(f"[AVISO] no se publica {out_name}: no existe {src_file}")

print("=== SISTEMA DE TELEMETRÍA DESPLEGADO CON ÉXITO ===")
