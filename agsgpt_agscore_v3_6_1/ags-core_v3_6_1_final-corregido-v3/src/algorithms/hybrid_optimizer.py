"""
ALGMATH-04: Bucle hibrido cuantico-clasico con escala logaritmica y criterio de parada.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import differential_evolution
from src.quantum_core.ansatz_hamiltonian import (
    QuantumBackendStatus,
    build_reduced_hamiltonian_matrix,
    expectation_energy_j,
)
from src.chem_bio_meta.coupled_models import mrco_v12_surrogate, reflection_s11_db


def run_hybrid_optimization(
    tol_x: float = 1e-6,
    tol_j: float = 1e-6,
    w_s11: float = 0.1,
    seed: int = 123,
) -> dict:
    """[MODELO] Optimiza x = [period_m, fill_factor, thickness_m, xi_omega, theta0, theta1]."""
    status = QuantumBackendStatus()
    h_mat = build_reduced_hamiltonian_matrix(
        e_dissociation_j=1.54 * 1.602176634e-19,
        dipole_cm=1.0e-30,
        e_field_v_m=1.0e5,
    )
    history: dict[str, list] = {"x": [], "j": []}

    def objective(vec: np.ndarray) -> float:
        a_m, fill, h_m, xi_w, th0, th1 = vec
        eta_rf = mrco_v12_surrogate(a_m, fill, h_m, xi_w)
        s11, _ = reflection_s11_db(
            z_surface_ohm=12.0 + 1j * 35.0 * (xi_w - 1.0),
            z_medium_ohm=38.0 - 1j * 10.0,
        )
        e_q = expectation_energy_j(np.array([th0, th1]), h_mat)
        j_val = -eta_rf + w_s11 * np.log10(abs(s11) ** 2 + 1e-9) + 1e18 * e_q
        history["x"].append(vec.copy())
        history["j"].append(float(j_val))
        return float(j_val)

    bounds = [
        (8.5e-6, 17.0e-6),
        (0.35, 0.75),
        (1.8e-6, 3.8e-6),
        (0.7, 1.4),
        (0.0, np.pi),
        (-np.pi, np.pi),
    ]
    res = differential_evolution(objective, bounds, popsize=12, tol=tol_j, seed=seed)

    dx = float(np.linalg.norm(history["x"][-1] - history["x"][-2])) if len(history["x"]) >= 2 else np.inf
    dj = float(abs(history["j"][-1] - history["j"][-2])) if len(history["j"]) >= 2 else np.inf
    converged = bool(res.success and (dx < tol_x or dj < tol_j))

    return {
        "backend": status.mode,
        "qpu_hardware": status.qpu_hardware,
        "x_opt": res.x.tolist(),
        "j_opt": float(res.fun),
        "converged": converged,
        "dx": dx,
        "dj": dj,
    }


if __name__ == "__main__":
    print(run_hybrid_optimization())
