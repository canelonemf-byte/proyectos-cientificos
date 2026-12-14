"""
QMETA-02 (SUB-Q-CIRC): Modelo variacional H(theta) en modo simulacion/hibrido.
Nota: Sin acceso a QPU real; limites hardware marcados como [NO_CONFIRMADO].
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class QuantumBackendStatus:
    mode: str = "simulacion_hibrida"
    qpu_hardware: str = "[NO_CONFIRMADO: QPU_hardware]"
    shots: str = "[NO_CONFIRMADO: n_shots]"
    coupling_map: str = "[NO_CONFIRMADO: coupling_map]"


def build_reduced_hamiltonian_matrix(
    e_dissociation_j: float,
    dipole_cm: float,
    e_field_v_m: float,
) -> np.ndarray:
    """
    [MODELO] Matriz hermitica 2x2 efectiva para perturbacion dipolar de I2.
    """
    coupling = dipole_cm * e_field_v_m
    return np.array(
        [
            [0.0, -coupling],
            [-coupling, e_dissociation_j],
        ],
        dtype=np.complex128,
    )


def ansatz_statevector(theta: np.ndarray) -> np.ndarray:
    """[MODELO] Estado variacional complejo |psi(theta)> en C^2."""
    if theta.size < 2:
        raise ValueError("Se requieren al menos 2 parametros en theta.")
    alpha = np.cos(theta[0] / 2.0)
    beta = np.exp(1j * theta[1]) * np.sin(theta[0] / 2.0)
    psi = np.array([alpha, beta], dtype=np.complex128)
    return psi / np.linalg.norm(psi)


def expectation_energy_j(theta: np.ndarray, h_mat: np.ndarray) -> float:
    """[MODELO] Valor esperado <psi(theta)|H|psi(theta)> en Joules (J)."""
    psi = ansatz_statevector(theta)
    energy = np.vdot(psi, h_mat @ psi)
    return float(np.real(energy))
