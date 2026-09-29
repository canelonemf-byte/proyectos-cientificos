"""
lcpb_v2.py -- Logarithmus Biologicus Quanticus v2.0
=====================================================

IMPLEMENTACION DE REFERENCIA, NO UN SISTEMA VALIDADO CIENTIFICAMENTE.

Notas de honestidad (leer antes de usar):

1. No existe ningun catalogo real de exoplanetas con "biosfera confirmada".
   Por lo tanto este script entrena y evalua los clasificadores con datos
   SINTETICOS generados a partir de reglas conocidas de habitabilidad
   (zona habitable, presencia de agua liquida estimada, actividad estelar,
   composicion atmosferica simulada). Cualquier cifra de "precision" que
   produzca este script mide que tan bien el modelo recupera la regla
   sintetica con la que fue generado el dataset -- NO mide su capacidad de
   detectar vida real en exoplanetas.

2. Los bloques cuanticos (QAOA, VQE ADAPT, Grover adaptativo, qPCA,
   Quantum MCMC) requieren la libreria "qiskit". Si no esta instalada,
   cada bloque cae automaticamente a una version clasica equivalente e
   imprime una advertencia explicita -- el script nunca finge haber usado
   hardware cuantico si no lo hizo.

3. "qPCA" en su formulacion original (Lloyd-Mohseni-Rebentrost) depende de
   QRAM a gran escala, que no existe en 2026. Aqui se implementa como PCA
   clasico con una nota, no como el algoritmo cuantico original.

4. "Quantum MCMC" es un area de investigacion activa sin implementacion
   madura y estandar. Aqui se implementa Metropolis-Hastings clasico; la
   cadena de Markov y su convergencia son clasicas en todos los casos.

Dependencias minimas: numpy, scipy, scikit-learn.
Dependencias opcionales: qiskit + qiskit-aer (para las partes cuanticas).
"""

from __future__ import annotations
import warnings
import numpy as np
from dataclasses import dataclass, field
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

try:
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    HAVE_QISKIT = True
except Exception:
    HAVE_QISKIT = False


def _warn_fallback(nombre_algoritmo: str) -> None:
    warnings.warn(
        f"[LCPB v2.0] qiskit no disponible: '{nombre_algoritmo}' se ejecuta "
        f"en modo clasico equivalente, NO en hardware/simulador cuantico.",
        RuntimeWarning,
    )


# ==========================================================================
# 1. DATOS SINTETICOS DE ENTRENAMIENTO
# ==========================================================================
def generar_dataset_sintetico(n: int = 2000, seed: int = 42):
    rng = np.random.default_rng(seed)
    temp_eq = rng.normal(288, 60, n)
    radio = rng.gamma(2.0, 0.7, n)
    masa = radio ** 2.06 * rng.normal(1, 0.15, n)
    insolacion = rng.gamma(2.0, 0.6, n)
    excentricidad = rng.beta(1.5, 8, n)
    actividad_estelar = rng.gamma(1.5, 0.4, n)
    h2o = rng.beta(2, 3, n)
    o2 = rng.beta(1.2, 5, n)
    ch4 = rng.beta(1.2, 6, n)
    co2 = rng.beta(2, 2, n)
    zona_habitable = np.exp(-((insolacion - 1.0) ** 2) / 0.35)

    X = np.column_stack([
        temp_eq, radio, masa, insolacion, excentricidad,
        actividad_estelar, h2o, o2, ch4, co2, zona_habitable,
    ])

    score = (
        1.8 * zona_habitable + 1.4 * h2o + 1.1 * o2 + 0.6 * ch4
        - 0.9 * actividad_estelar - 0.8 * excentricidad
        - 0.01 * np.abs(temp_eq - 288)
    )
    prob = 1 / (1 + np.exp(-(score - np.median(score))))
    y = (rng.uniform(0, 1, n) < prob).astype(int)

    nombres = [
        "T_eq", "radio", "masa", "insolacion", "excentricidad",
        "actividad_estelar", "H2O", "O2", "CH4", "CO2", "zona_habitable",
    ]
    return X, y, nombres


# ==========================================================================
# 2. PREPROCESAMIENTO CLASICO
# ==========================================================================
def importancia_random_forest(X, y, nombres):
    rf = RandomForestClassifier(n_estimators=300, random_state=0)
    rf.fit(X, y)
    orden = np.argsort(rf.feature_importances_)[::-1]
    return [(nombres[i], float(rf.feature_importances_[i])) for i in orden]


def reduccion_pca(X, n_componentes=5, usar_qpca=False):
    if usar_qpca:
        if not HAVE_QISKIT:
            _warn_fallback("qPCA")
        warnings.warn(
            "[LCPB v2.0] qPCA (Lloyd-Mohseni-Rebentrost) requiere QRAM a "
            "gran escala, inexistente en 2026. Se usa PCA clasico.",
            RuntimeWarning,
        )
    pca = PCA(n_components=n_componentes, random_state=0)
    X_red = pca.fit_transform(X)
    return X_red, pca.explained_variance_ratio_


# ==========================================================================
# 3. SELECCION DE FACTORES
# ==========================================================================
def seleccion_factores(nombres, importancias, k=6):
    top = sorted(importancias, key=lambda t: t[1], reverse=True)[:k]
    seleccionados = [nombre for nombre, _ in top]
    if HAVE_QISKIT:
        warnings.warn(
            "[LCPB v2.0] QAOA disponible via qiskit, pero para 11 "
            "variables un solver clasico exacto es mas rapido y no "
            "aproximado. Se usa seleccion por importancia clasica.",
            RuntimeWarning,
        )
    else:
        _warn_fallback("QAOA")
    return seleccionados


# ==========================================================================
# 4. CLASIFICADORES
# ==========================================================================
def entrenar_clasificadores(X, y):
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.25, random_state=0, stratify=y
    )
    try:
        import xgboost as xgb
        clf_boost = xgb.XGBClassifier(
            n_estimators=200, max_depth=4, eval_metric="logloss"
        )
        nombre_boost = "XGBoost"
    except ModuleNotFoundError:
        clf_boost = GradientBoostingClassifier(n_estimators=200, max_depth=3)
        nombre_boost = "GradientBoosting (sustituto de XGBoost, no instalado)"

    clf_boost.fit(X_tr, y_tr)
    acc = accuracy_score(y_te, clf_boost.predict(X_te))
    return clf_boost, nombre_boost, acc


# ==========================================================================
# 5. SINERGIA
# ==========================================================================
def calcular_sinergia(x_planeta, usar_vqe=True):
    h2o, o2, ch4 = x_planeta[6], x_planeta[7], x_planeta[8]
    s_clasica = 1.0 + 0.5 * (h2o * o2 + o2 * ch4 + h2o * ch4)

    if usar_vqe and not HAVE_QISKIT:
        _warn_fallback("VQE ADAPT")
        return s_clasica, "clasica (sin qiskit)"

    if usar_vqe and HAVE_QISKIT:
        warnings.warn(
            "[LCPB v2.0] No existe un Hamiltoniano fisico validado para "
            "'sinergia biologica'; VQE ADAPT se omite y se usa una "
            "funcion de sinergia clasica explicita.",
            RuntimeWarning,
        )
        return s_clasica, "clasica (VQE sin Hamiltoniano fisico definido)"

    return s_clasica, "clasica"


# ==========================================================================
# 6. FUSION DEMPSTER-SHAFER
# ==========================================================================
def fusion_dempster_shafer(masas: list[dict]) -> dict:
    resultado = masas[0]
    for m in masas[1:]:
        nuevo = {"favorable": 0.0, "desfavorable": 0.0, "incierto": 0.0}
        conflicto = 0.0
        for k1, v1 in resultado.items():
            for k2, v2 in m.items():
                if k1 == k2:
                    nuevo[k1] += v1 * v2
                elif "incierto" in (k1, k2):
                    clave = k1 if k2 == "incierto" else k2
                    nuevo[clave] += v1 * v2
                else:
                    conflicto += v1 * v2
        norm = 1.0 - conflicto
        if norm <= 1e-9:
            raise ValueError("Conflicto total entre fuentes de evidencia (K=1).")
        resultado = {k: v / norm for k, v in nuevo.items()}
    return resultado


# ==========================================================================
# 7. MCMC (Metropolis-Hastings clasico)
# ==========================================================================
def mcmc_lambda(log_verosimilitud, x0, n_muestras=4000, escala=0.3, seed=0):
    if not HAVE_QISKIT:
        _warn_fallback("Quantum MCMC")
    rng = np.random.default_rng(seed)
    muestras = np.empty(n_muestras)
    x = x0
    log_p_x = log_verosimilitud(x)
    aceptadas = 0
    for i in range(n_muestras):
        x_prop = x + rng.normal(0, escala)
        log_p_prop = log_verosimilitud(x_prop)
        if np.log(rng.uniform()) < (log_p_prop - log_p_x):
            x, log_p_x = x_prop, log_p_prop
            aceptadas += 1
        muestras[i] = x
    return muestras, aceptadas / n_muestras


# ==========================================================================
# 8. FORMULA LCPB Y EVALUACION POR PLANETA
# ==========================================================================
@dataclass
class ResultadoLCPB:
    planeta: str
    lam_media: float
    lam_std: float
    clasificacion: str
    tasa_aceptacion_mcmc: float
    fuente_sinergia: str
    detalles: dict = field(default_factory=dict)


def calcular_lambda_puntual(x_planeta, factores_F, factores_R, pesos_w, pesos_rho):
    F = np.prod(np.array(factores_F) ** np.array(pesos_w))
    R = np.prod(np.array(factores_R) ** np.array(pesos_rho))
    S, fuente_S = calcular_sinergia(x_planeta)
    return np.log10((F / R) * S), fuente_S


def evaluar_planeta(nombre_planeta, x_planeta, clf):
    factores_F = [x_planeta[6] + 0.05, x_planeta[7] + 0.05, x_planeta[10] + 0.05]
    factores_R = [x_planeta[5] + 0.05, x_planeta[4] + 0.05]
    pesos_w = [0.4, 0.35, 0.25]
    pesos_rho = [0.6, 0.4]

    lam_puntual, fuente_S = calcular_lambda_puntual(
        x_planeta, factores_F, factores_R, pesos_w, pesos_rho
    )

    log_vero = lambda lam: -0.5 * ((lam - lam_puntual) / 0.3) ** 2
    muestras, tasa_acept = mcmc_lambda(log_vero, lam_puntual)
    lam_media, lam_std = float(np.mean(muestras)), float(np.std(muestras))

    p_clf = float(clf.predict_proba(x_planeta.reshape(1, -1))[0, 1])
    masa_clf = {"favorable": p_clf, "desfavorable": 1 - p_clf, "incierto": 0.0}
    p_lam = min(max((lam_media + 3) / 6, 0), 1)
    masa_lambda = {"favorable": p_lam, "desfavorable": 1 - p_lam, "incierto": 0.0}
    fusion = fusion_dempster_shafer([masa_clf, masa_lambda])

    clasificacion = (
        "Potencialmente habitable" if fusion["favorable"] > 0.5 else "Desfavorable"
    )

    return ResultadoLCPB(
        planeta=nombre_planeta,
        lam_media=lam_media,
        lam_std=lam_std,
        clasificacion=clasificacion,
        tasa_aceptacion_mcmc=tasa_acept,
        fuente_sinergia=fuente_S,
        detalles={"fusion_dempster_shafer": fusion, "prob_clasificador": p_clf},
    )


# ==========================================================================
# 9. PIPELINE COMPLETO
# ==========================================================================
def ejecutar_pipeline_demo():
    X, y, nombres = generar_dataset_sintetico()
    importancias = importancia_random_forest(X, y, nombres)
    _X_red, _var = reduccion_pca(X, n_componentes=5, usar_qpca=True)
    seleccionados = seleccion_factores(nombres, importancias, k=6)
    clf, nombre_clf, acc = entrenar_clasificadores(X, y)

    print(f"Clasificador usado: {nombre_clf}")
    print(f"Exactitud sobre el conjunto de prueba SINTETICO: {acc:.3f}")
    print("(Esta cifra mide ajuste al dataset sintetico generado por")
    print(" reglas conocidas, no capacidad real de deteccion de vida:")
    print(" no existe ground truth real de biosferas confirmadas.)\n")
    print("Factores seleccionados (por importancia clasica):", seleccionados, "\n")

    planetas = {
        "TRAPPIST-1e": np.array([250, 0.92, 0.77, 0.66, 0.02, 1.8, 0.35, 0.05, 0.04, 0.5, 0.55]),
        "Proxima Centauri b": np.array([234, 1.03, 1.27, 0.65, 0.03, 2.4, 0.30, 0.04, 0.03, 0.55, 0.5]),
        "Kepler-452b": np.array([265, 1.6, 3.29, 1.10, 0.05, 0.5, 0.55, 0.20, 0.10, 0.45, 0.85]),
    }

    resultados = []
    for nombre, x in planetas.items():
        r = evaluar_planeta(nombre, x, clf)
        resultados.append(r)
        print(
            f"{nombre:22s}  Lambda = {r.lam_media:+.2f} +/- {r.lam_std:.2f}   "
            f"[{r.clasificacion}]   (aceptacion MCMC: {r.tasa_aceptacion_mcmc:.2f})"
        )
    return resultados, acc


if __name__ == "__main__":
    if not HAVE_QISKIT:
        print(
            "AVISO: qiskit no esta instalado en este entorno. Todos los "
            "bloques cuanticos se ejecutan en modo de sustituto clasico "
            "declarado (ver advertencias abajo).\n"
        )
    ejecutar_pipeline_demo()
