"""
Pruebas unitarias de coherencia dimensional SI, barrido de rejillas,
auditoria de licencias/etiquetas y estructura del repositorio.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.chem_bio_meta.coupled_models import child_langmuir_jmax_a_m2, mrco_v12_surrogate
from src.algorithms.hybrid_optimizer import run_hybrid_optimization
from src.bots.repo_auditor import audit_csv_parameters, audit_markdown_tags
from scripts.license_header_audit import scan_repository
from scripts.grid_voltage_sweep import run_grid_voltage_sweep


class TestDimensionalAndIO(unittest.TestCase):
    def test_child_langmuir_positive_si(self) -> None:
        m_i_kg = 126.9 * 1.6605390666e-27
        j_max = child_langmuir_jmax_a_m2(v_total_v=1200.0, ion_mass_kg=m_i_kg, l_eff_m=6.0e-4)
        self.assertTrue(np.isfinite(j_max) and j_max > 0.0)

    def test_mrco_v12_bounds(self) -> None:
        eta = mrco_v12_surrogate(1.178e-5, 0.59, 3.32e-6, 1.0)
        self.assertTrue(0.38 <= eta <= 0.62)

    def test_hybrid_optimizer_runs(self) -> None:
        res = run_hybrid_optimization(tol_x=1e-4, tol_j=1e-4)
        self.assertEqual(res["backend"], "simulacion_hibrida")
        self.assertIn("[NO_CONFIRMADO", res["qpu_hardware"])
        self.assertEqual(len(res["x_opt"]), 6)

    def test_repo_csv_and_markdown_audit(self) -> None:
        report = audit_csv_parameters(ROOT / "data" / "parametros_simbolicos.csv")
        self.assertTrue(report["ok"])
        self.assertEqual(report["duplicates"], [])
        self.assertEqual(report["invalid_tags"], [])
        self.assertGreaterEqual(audit_markdown_tags(ROOT / "docs" / "compendio_ecuaciones.md"), 8)

    def test_license_and_secret_audit(self) -> None:
        scan = scan_repository(ROOT)
        self.assertTrue(scan["ok"], msg=f"License/secret audit failed: {scan}")

    def test_grid_voltage_sweep_monotonic(self) -> None:
        rows = run_grid_voltage_sweep(v_min=800.0, v_max=1500.0, n_points=15)
        self.assertEqual(len(rows), 15)
        self.assertEqual(rows[0]["v_screen_V"], 800.0)
        self.assertEqual(rows[-1]["v_screen_V"], 1500.0)
        self.assertLess(rows[0]["j_max_CL_A_m2"], rows[-1]["j_max_CL_A_m2"])


if __name__ == "__main__":
    unittest.main()
