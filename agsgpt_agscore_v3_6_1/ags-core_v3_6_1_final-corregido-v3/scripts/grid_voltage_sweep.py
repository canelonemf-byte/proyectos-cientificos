"""
MEI-RIT v2.0: Parametric Grid Voltage Sweep (800 V - 1500 V) for Molybdenum Grids.
Evaluates Child-Langmuir space-charge current limit, exhaust velocity, and thrust scaling.
All quantities in strict SI units.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.chem_bio_meta.coupled_models import E_CHARGE_C, child_langmuir_jmax_a_m2

M_I_PLUS_KG = 126.90447 * 1.6605390666e-27  # [HECHO] Masa ion I+ (kg)
G0_M_S2 = 9.80665  # [HECHO] Gravedad estandar (m/s^2)


def run_grid_voltage_sweep(
    v_min: float = 800.0,
    v_max: float = 1500.0,
    n_points: int = 15,
    v_accel: float = -180.0,
    l_gap_m: float = 5.08e-4,
    t_screen_m: float = 3.0e-4,
    d_aperture_m: float = 1.32e-3,
    open_area_fraction: float = 0.50,
    thruster_radius_m: float = 1.5e-2,
) -> list[dict]:
    """
    [MODELO] Barrido parametrico de voltaje en rejilla pantalla (800-1500 V).
    Usa longitud efectiva l_e = sqrt((l_gap + t_screen)^2 + d_aperture^2 / 4).
    """
    l_eff_m = float(np.sqrt((l_gap_m + t_screen_m) ** 2 + (d_aperture_m**2) / 4.0))
    area_beam_m2 = float(np.pi * (thruster_radius_m**2) * open_area_fraction)

    voltages = np.linspace(v_min, v_max, n_points)
    results = []
    for v_screen in voltages:
        v_total = float(v_screen - v_accel)
        j_max = child_langmuir_jmax_a_m2(v_total_v=v_total, ion_mass_kg=M_I_PLUS_KG, l_eff_m=l_eff_m)
        v_exhaust_m_s = float(np.sqrt(2.0 * E_CHARGE_C * v_screen / M_I_PLUS_KG))
        isp_ideal_s = v_exhaust_m_s / G0_M_S2
        e_field_gap_v_m = v_total / l_gap_m
        results.append(
            {
                "v_screen_V": round(float(v_screen), 2),
                "v_total_V": round(v_total, 2),
                "j_max_CL_A_m2": round(j_max, 3),
                "i_max_CL_mA": round(j_max * area_beam_m2 * 1e3, 3),
                "v_exhaust_I_plus_m_s": round(v_exhaust_m_s, 1),
                "isp_ideal_I_plus_s": round(isp_ideal_s, 1),
                "gap_field_MV_m": round(e_field_gap_v_m / 1e6, 3),
            }
        )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="MEI-RIT Molybdenum Grid Voltage Sweep (800-1500 V)")
    parser.add_argument("--out-csv", type=Path, default=None)
    parser.add_argument("--check", action="store_true", help="Verify physical monotonicity and exit 0.")
    args = parser.parse_args()

    rows = run_grid_voltage_sweep()
    if args.out_csv is not None:
        args.out_csv.parent.mkdir(parents=True, exist_ok=True)
        with args.out_csv.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    if args.check:
        j_vals = [r["j_max_CL_A_m2"] for r in rows]
        assert len(rows) == 15
        assert all(j_vals[i] < j_vals[i + 1] for i in range(len(j_vals) - 1)), "J_max must increase monotonically"
        print(json.dumps({"status": "GRID_SWEEP_OK", "points": len(rows), "sample_min": rows[0], "sample_max": rows[-1]}, indent=2))
        return 0

    print(json.dumps(rows, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
