"""
QMETA-02 + CHEMBIO-03: Modelos acoplados de metasuperficie, plasma y extensiones log.
Unidades estrictas en SI.
"""
from __future__ import annotations

import numpy as np

KB_J_K = 1.380649e-23  # [HECHO] Constante de Boltzmann (J/K)
EPS0_F_M = 8.854187817e-12  # [HECHO] Permitividad del vacio (F/m)
E_CHARGE_C = 1.602176634e-19  # [HECHO] Carga elemental (C)


def mrco_v12_surrogate(
    period_m: float,
    fill_factor: float,
    thickness_m: float,
    xi_omega: float,
) -> float:
    """[MODELO] Eficiencia de acoplamiento RF surrogate (MRCO v1.2)."""
    a_um = period_m * 1e6
    h_um = thickness_m * 1e6
    g_geom = (
        0.42
        + 0.23
        * np.exp(-((a_um - 12.0) ** 2) / (2.0 * 1.6**2))
        * (fill_factor / 0.59)
        * np.tanh(h_um / 1.5)
    )
    phi_freq = np.exp(-0.8 * (xi_omega - 1.0) ** 2)
    pi_plasma = 1.0 - 0.04 * (h_um / 3.32) ** 2
    loss_mat = 1.0 - 0.02 * ((h_um - 2.5) ** 2) / 4.0
    eta = g_geom * phi_freq * pi_plasma * loss_mat
    return float(np.clip(eta, 0.38, 0.62))


def reflection_s11_db(
    z_surface_ohm: complex,
    z_medium_ohm: complex,
    z0_ohm: float = 50.0,
) -> tuple[complex, float]:
    """[MODELO] Coeficiente S11 complejo y perdida de retorno en dB."""
    z_load = z_surface_ohm + z_medium_ohm
    s11 = (z_load - z0_ohm) / (z_load + z0_ohm)
    rl_db = -20.0 * np.log10(max(abs(s11), 1e-12))
    return s11, float(rl_db)


def child_langmuir_jmax_a_m2(
    v_total_v: float,
    ion_mass_kg: float,
    l_eff_m: float,
) -> float:
    """[HECHO] Densidad de corriente maxima limitada por carga espacial (A/m^2)."""
    return float(
        (4.0 * EPS0_F_M / 9.0)
        * np.sqrt(2.0 * E_CHARGE_C / ion_mass_kg)
        * (v_total_v**1.5)
        / (l_eff_m**2)
    )


def catalytic_log_gain(
    alpha_r: float,
    delta_e2_v2_m2: float,
    temp_k: float,
) -> float:
    """[HIPOTESIS] Ganancia catalitica ln(r_meta/r_0) en escala logaritmica."""
    return float((alpha_r * delta_e2_v2_m2) / (2.0 * KB_J_K * temp_k))
