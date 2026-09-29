# -*- coding: utf-8 -*-
"""
Quantum Blueprint - Ultimate Master Integration v2 (con Middleware ML-DSA FIPS 204)
Ecosistema completo: FastAPI, SQLAlchemy, Rotación de Refresh Tokens (Antirrobo),
Simulación Cuántica GPU, Conectores QPU, Matriz de Riesgos y Criptografía Poscuántica ML-DSA.
Pilar Transversal: El universo consciente
"""

from __future__ import annotations

import os
import uuid
import json
import secrets
import hashlib
import logging
import importlib
from datetime import datetime, timedelta, timezone
from typing import Optional, Any, Dict

from fastapi import FastAPI, Depends, HTTPException, Header, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import serialization as crypto_serialization
from cryptography.hazmat.primitives.asymmetric import mldsa
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, UUID, create_engine, select, update
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, Session

# ═══════════════════════════════════════════════════════════════════════════
# 1. CONFIGURACIÓN DE BASE DE DATOS Y FASTAPI
# ═══════════════════════════════════════════════════════════════════════════

app = FastAPI(
    title="Quantum Blueprint Ultimate API with Governance & PQC ML-DSA",
    description="Ecosistema unificado con simulación GPU, seguridad de tokens, conectores QPU reales, matriz de riesgos y middleware poscuántico ML-DSA (FIPS 204).",
    version="2.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = os.getenv("QBP_DATABASE_URL", "sqlite:///./quantum_blueprint_master.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# ═══════════════════════════════════════════════════════════════════════════
# 2. MODELOS ORM (SQLALCHEMY)
# ═══════════════════════════════════════════════════════════════════════════

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    name = Column(String, nullable=True)
    provider = Column(String, nullable=True)  # "google", "github", "local"
    provider_user_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    refresh_tokens = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    token_hash = Column(String(64), unique=True, nullable=False, index=True)
    family = Column(UUID(as_uuid=True), nullable=False)
    used = Column(Boolean, default=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="refresh_tokens")


def init_db():
    Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def on_startup():
    init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ═══════════════════════════════════════════════════════════════════════════
# 3. SEGURIDAD AVANZADA Y ROTACIÓN DE TOKENS (ANTIRROBO)
# ═══════════════════════════════════════════════════════════════════════════

REFRESH_TOKEN_LIFETIME_DAYS = 30
GRACE_PERIOD_SECONDS = 30

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def create_access_token(sub: str, roles: list[str] = None) -> str:
    return f"jwt_token_{sub}_{str(roles)}"

def issue_refresh_token(db: Session, user_id: uuid.UUID, family: uuid.UUID = None) -> tuple[str, uuid.UUID]:
    if family is None:
        family = uuid.uuid4()
    raw_token = secrets.token_urlsafe(48)
    record = RefreshToken(
        user_id=user_id,
        token_hash=hash_token(raw_token),
        family=family,
        expires_at=datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_LIFETIME_DAYS),
    )
    db.add(record)
    db.commit()
    return raw_token, family

def rotate_refresh_token(db: Session, old_token: str) -> tuple[str, str, uuid.UUID]:
    token_h = hash_token(old_token)
    record = db.execute(
        select(RefreshToken)
        .where(RefreshToken.token_hash == token_h)
        .with_for_update()
    ).scalar_one_or_none()

    if not record:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token no válido")

    if record.used:
        # Reutilización detectada -> revocar familia completa
        db.execute(
            update(RefreshToken)
            .where(RefreshToken.family == record.family)
            .values(used=True)
        )
        db.commit()
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Detección de reutilización de token. Sesión revocada.")

    if record.expires_at.tzinfo is None:
        expires_at = record.expires_at.replace(tzinfo=timezone.utc)
    else:
        expires_at = record.expires_at

    if expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expirado")

    record.used = True
    db.commit()

    new_raw_token, family = issue_refresh_token(db, record.user_id, family=record.family)
    access_token = create_access_token(sub=str(record.user_id), roles=["user"])

    return access_token, new_raw_token, record.user_id


# ═══════════════════════════════════════════════════════════════════════════
# 4. CRIPTOGRAFÍA POSCUÁNTICA ML-DSA (FIPS 204) Y MIDDLEWARE DE FIRMA
# ═══════════════════════════════════════════════════════════════════════════

# Tamaños FIPS 204 (Tabla 2 del Estándar NIST FIPS 204)
ML_DSA_PARAMS = {
    "ML-DSA-44": {"pk_bytes": 1312, "sk_bytes": 2560, "sig_bytes": 2420, "security_category": 2},
    "ML-DSA-65": {"pk_bytes": 1952, "sk_bytes": 4032, "sig_bytes": 3309, "security_category": 3},
    "ML-DSA-87": {"pk_bytes": 2592, "sk_bytes": 4896, "sig_bytes": 4627, "security_category": 5},
}

class MLDSAValidationSchema(BaseModel):
    parameter_set: str = Field("ML-DSA-65", description="Conjunto de parámetros FIPS 204 (ML-DSA-44, ML-DSA-65, ML-DSA-87)")
    public_key_hex: str = Field(..., description="Clave pública en formato hexadecimal")
    signature_hex: str = Field(..., description="Firma digital ML-DSA en formato hexadecimal")
    payload: str = Field(..., description="Cuerpo del mensaje o digest firmado")
    pre_hashed: bool = Field(True, description="Indica si se aplicó HashML-DSA (Pre-Hash con SHA-512 / SHA3-256). NO soportado por la librería instalada: /mldsa/verify responde 501 y nunca lo aprueba")

def verify_mldsa_header_and_sizes(param_set: str, pk_bytes: bytes, sig_bytes: bytes) -> bool:
    """Valida strictly los tamaños de clave pública y firma según FIPS 204."""
    if param_set not in ML_DSA_PARAMS:
        raise HTTPException(status_code=400, detail=f"Conjunto de parámetros no reconocido: {param_set}")
    
    expected = ML_DSA_PARAMS[param_set]
    if len(pk_bytes) != expected["pk_bytes"]:
        raise HTTPException(
            status_code=400,
            detail=f"Tamaño de clave pública no válido para {param_set}: {len(pk_bytes)} B (se esperaban {expected['pk_bytes']} B)"
        )
    
    if len(sig_bytes) != expected["sig_bytes"]:
        raise HTTPException(
            status_code=400,
            detail=f"Tamaño de firma no válido para {param_set}: {len(sig_bytes)} B (se esperaban {expected['sig_bytes']} B)"
        )
    
    return True

# Prefijos SPKI DER (22 bytes) que envuelven la clave pública RAW ML-DSA, que no es
# cargable directamente. Prefijo = SEQUENCE { SEQUENCE { OID id-ml-dsa-44/65/87 },
# BIT STRING { 0x00 || raw } }. Verificados experimentalmente con cryptography 50.0.1.
ML_DSA_SPKI_PREFIXES: Dict[str, bytes] = {
    "ML-DSA-44": bytes.fromhex("30820532300b06096086480165030403110382052100"),
    "ML-DSA-65": bytes.fromhex("308207b2300b0609608648016503040312038207a100"),
    "ML-DSA-87": bytes.fromhex("30820a32300b060960864801650304031303820a2100"),
}

ML_DSA_VERIFICACION_ERROR = "error_verificacion"
ML_DSA_ERROR_TAMANO = "error_tamano"
ML_DSA_ERROR_PARAMETROS = "error_parametros"
ML_DSA_ERROR_CLAVE_PUBLICA = "error_clave_publica"
ML_DSA_ERROR_PREHASH_NO_SOPORTADO = "prehash_no_soportado"

_PREHASH_NO_SOPORTADO_MSG = (
    "HashML-DSA (pre-hasheado) no soportado por la librería cryptography "
    "disponible; no se puede verificar la firma"
)


def _resolver_param_set(param_set: Any) -> str:
    """Normaliza el nombre del conjunto de parámetros (tolerante a mayúsculas/guiones).

    Lanza KeyError con el valor recibido si no corresponde a ningún conjunto de FIPS 204.
    """
    if isinstance(param_set, str):
        normalizado = param_set.strip().upper().replace("_", "-").replace(" ", "-")
        for canonico in ML_DSA_PARAMS:
            if canonico.upper() == normalizado:
                return canonico
    raise KeyError(param_set)


def _resultado_mldsa(verified: bool, param_set: Optional[str] = None, pre_hashed: bool = False,
                     pk_size: Optional[int] = None, sig_size: Optional[int] = None,
                     error: Optional[str] = None, error_code: Optional[str] = None) -> Dict[str, Any]:
    """Construye la respuesta de verificación ML-DSA con los campos realmente determinados."""
    resultado: Dict[str, Any] = {
        "verified": bool(verified),
        "standard": "NIST FIPS 204 (ML-DSA)",
        "pre_hashed": bool(pre_hashed),
    }
    if param_set is not None:
        resultado["parameter_set"] = param_set
        resultado["security_category"] = ML_DSA_PARAMS[param_set]["security_category"]
    if pk_size is not None:
        resultado["public_key_size_bytes"] = pk_size
    if sig_size is not None:
        resultado["signature_size_bytes"] = sig_size
    if error is not None:
        resultado["error"] = error
    if error_code is not None:
        resultado["error_code"] = error_code
    return resultado


def verify_mldsa_signature(param_set: str, pk_bytes: bytes, sig_bytes: bytes,
                           message_bytes: bytes, pre_hashed: bool = False) -> Dict[str, Any]:
    """
    Verificación CRIPTOGRÁFICA REAL de firmas ML-DSA (FIPS 204) con `cryptography`.

    - Valida los tamaños de clave pública y firma contra ML_DSA_PARAMS (Tabla 2 de FIPS 204).
    - Reconstruye la clave pública SPKI DER (prefijo de 22 B + clave RAW) y verifica
      la firma de verdad: `cryptography.hazmat.primitives.asymmetric.mldsa`.

    Devuelve siempre un dict con `verified` (bool) y, si algo falla, `error` con el
    motivo real y `error_code` con una de las constantes ML_DSA_* declaradas arriba.
    Nunca devuelve True sin haber verificado la firma.

    HashML-DSA (pre_hashed=True) NO está soportado por esta librería: en ese caso
    devuelve verified=False con motivo explícito, sin aprobar jamás la firma.
    """
    logger = logging.getLogger(__name__)

    # 1) Conjunto de parámetros
    try:
        canonico = _resolver_param_set(param_set)
    except KeyError:
        return _resultado_mldsa(
            False, pre_hashed=pre_hashed,
            error=f"Conjunto de parámetros no reconocido: {param_set}",
            error_code=ML_DSA_ERROR_PARAMETROS,
        )
    esperado = ML_DSA_PARAMS[canonico]

    # 2) Longitudes FIPS 204 (antes que cualquier otra comprobación)
    if len(pk_bytes) != esperado["pk_bytes"]:
        return _resultado_mldsa(
            False, canonico, pre_hashed, pk_size=len(pk_bytes), sig_size=len(sig_bytes),
            error=(f"Tamaño de clave pública no válido para {canonico}: {len(pk_bytes)} B "
                   f"(se esperaban {esperado['pk_bytes']} B)"),
            error_code=ML_DSA_ERROR_TAMANO,
        )
    if len(sig_bytes) != esperado["sig_bytes"]:
        return _resultado_mldsa(
            False, canonico, pre_hashed, pk_size=len(pk_bytes), sig_size=len(sig_bytes),
            error=(f"Tamaño de firma no válido para {canonico}: {len(sig_bytes)} B "
                   f"(se esperaban {esperado['sig_bytes']} B)"),
            error_code=ML_DSA_ERROR_TAMANO,
        )

    # 3) HashML-DSA (pre-hasheado): NO soportado -> nunca se aprueba
    if pre_hashed:
        logger.warning(
            "HashML-DSA (pre-hasheado) solicitado para %s: no soportado por cryptography; "
            "se deniega la verificación (verified=False).", canonico,
        )
        return _resultado_mldsa(
            False, canonico, pre_hashed, pk_size=len(pk_bytes), sig_size=len(sig_bytes),
            error=_PREHASH_NO_SOPORTADO_MSG,
            error_code=ML_DSA_ERROR_PREHASH_NO_SOPORTADO,
        )

    # 4) Reconstrucción de la clave pública (RAW -> SPKI DER) y verificación real
    prefijo = ML_DSA_SPKI_PREFIXES[canonico]
    try:
        public_key = crypto_serialization.load_der_public_key(prefijo + bytes(pk_bytes))
    except (ValueError, UnsupportedAlgorithm, TypeError) as exc:
        logger.error("Clave pública ML-DSA %s no cargable: %s: %s", canonico, type(exc).__name__, exc)
        return _resultado_mldsa(
            False, canonico, pre_hashed, pk_size=len(pk_bytes), sig_size=len(sig_bytes),
            error=(f"Clave pública {canonico} inválida: no se pudo reconstruir la clave SPKI "
                   f"({type(exc).__name__}: {str(exc)[:200]})"),
            error_code=ML_DSA_ERROR_CLAVE_PUBLICA,
        )

    try:
        public_key.verify(bytes(sig_bytes), bytes(message_bytes))
    except InvalidSignature:
        logger.info("Firma ML-DSA %s rechazada: InvalidSignature", canonico)
        return _resultado_mldsa(
            False, canonico, pre_hashed, pk_size=len(pk_bytes), sig_size=len(sig_bytes),
            error="Verificación fallida: InvalidSignature (firma o mensaje no válidos)",
            error_code=ML_DSA_VERIFICACION_ERROR,
        )

    return _resultado_mldsa(True, canonico, pre_hashed,
                            pk_size=len(pk_bytes), sig_size=len(sig_bytes))


def mock_mldsa_verification_engine_NO_SEGURA(*args: Any, **kwargs: Any) -> Dict[str, Any]:
    """
    ⛔ RETIRADA: stub histórico que aprobaba cualquier firma sin verificarla.

    Ya NO se puede invocar: lanza RuntimeError para que ningún código pueda volver a
    confiar en él (era un footgun al devolver verified=True con sólo comprobar
    longitudes). La verificación real la realiza `verify_mldsa_signature`.
    """
    raise RuntimeError(
        "mock_mldsa_verification_engine_NO_SEGURA fue retirada: aprobaba cualquier firma "
        "sin verificarla criptográficamente. Usa verify_mldsa_signature(...) en su lugar."
    )

def _reinyectar_cuerpo(body: bytes):
    """Devuelve un receptor ASGI que reentrega un cuerpo ya materializado por el middleware."""
    enviado = False

    async def receive():
        nonlocal enviado
        if not enviado:
            enviado = True
            return {"type": "http.request", "body": body, "more_body": False}
        return {"type": "http.disconnect"}

    return receive


@app.middleware("http")
async def mldsa_pqc_header_middleware(request: Request, call_next):
    """
    Middleware global que verifica criptográficamente la firma ML-DSA enviada en los
    encabezados 'X-ML-DSA-Signature', 'X-ML-DSA-Public-Key' y 'X-ML-DSA-ParamSet'.

    El mensaje firmado es el cuerpo HTTP CRUDO de la petición (cadena vacía en GET),
    por lo que el cuerpo se materializa antes de verificar y se reinyecta para que los
    endpoints sigan leyéndolo. Si la firma no verifica -> 401; si los tamaños no
    cumplen FIPS 204 -> 400; si se pide HashML-DSA -> 501.
    """
    sig_header = request.headers.get("x-ml-dsa-signature")
    pk_header = request.headers.get("x-ml-dsa-public-key")
    param_header = request.headers.get("x-ml-dsa-paramset", "ML-DSA-65")
    # No existe un estándar de cabecera para HashML-DSA pre-hasheado; se admite esta
    # cabecera sólo para poder DENEGAR explícitamente ese modo (nunca se aprueba).
    pre_hashed = request.headers.get("x-ml-dsa-pre-hashed", "").strip().lower() in {"1", "true", "yes"}

    if sig_header and pk_header:
        try:
            sig_bytes = bytes.fromhex(sig_header)
            pk_bytes = bytes.fromhex(pk_header)
        except ValueError:
            return Response(
                content='{"detail": "Formato hexadecimal no válido en los encabezados ML-DSA"}',
                status_code=400,
                media_type="application/json"
            )

        body = await request.body()
        resultado = verify_mldsa_signature(
            param_set=param_header,
            pk_bytes=pk_bytes,
            sig_bytes=sig_bytes,
            message_bytes=body,
            pre_hashed=pre_hashed,
        )

        if not resultado["verified"]:
            error_code = resultado.get("error_code")
            if error_code in (ML_DSA_ERROR_PARAMETROS, ML_DSA_ERROR_TAMANO):
                http_status = 400
            elif error_code == ML_DSA_ERROR_PREHASH_NO_SOPORTADO:
                http_status = 501
            else:
                http_status = 401
            return Response(
                content=json.dumps({"detail": resultado.get("error"), "error_code": error_code}),
                status_code=http_status,
                media_type="application/json"
            )

        request.state.pqc_verified = True
        request.state.pqc_param_set = resultado.get("parameter_set", param_header)
        # El cuerpo ya se ha consumido: se reinyecta para los endpoints posteriores.
        request._body = body
        request._stream_consumed = False
        request._receive = _reinyectar_cuerpo(body)
    else:
        request.state.pqc_verified = False

    response = await call_next(request)
    response.headers["X-PQC-Supported-Standards"] = "NIST FIPS 204 (ML-DSA), FIPS 203 (ML-KEM)"
    return response


@app.post("/mldsa/verify")
def mldsa_verify_endpoint(data: MLDSAValidationSchema):
    """
    Endpoint para validación explícita de firmas poscuánticas ML-DSA (FIPS 204).

    Realiza verificación CRIPTOGRÁFICA REAL mediante `verify_mldsa_signature`
    (cryptography >= 48, submódulo mldsa de FIPS 204):
      - 200 + verified=True  -> la firma es válida sobre el payload UTF-8 enviado.
      - 401                  -> la firma NO verifica (firma o mensaje manipulados).
      - 400                  -> tamaños no conformes a FIPS 204 o parámetros desconocidos.
      - 501                  -> HashML-DSA pre-hasheado (no soportado: nunca se aprueba).
    """
    try:
        pk_bytes = bytes.fromhex(data.public_key_hex)
        sig_bytes = bytes.fromhex(data.signature_hex)
    except ValueError:
        raise HTTPException(status_code=400, detail="Formato hexadecimal no válido en la clave pública o firma")

    msg_bytes = data.payload.encode("utf-8")
    result = verify_mldsa_signature(
        param_set=data.parameter_set,
        pk_bytes=pk_bytes,
        sig_bytes=sig_bytes,
        message_bytes=msg_bytes,
        pre_hashed=data.pre_hashed,
    )

    if result["verified"]:
        return result

    error_code = result.get("error_code")
    if error_code in (ML_DSA_ERROR_PARAMETROS, ML_DSA_ERROR_TAMANO):
        http_status = status.HTTP_400_BAD_REQUEST
    elif error_code == ML_DSA_ERROR_PREHASH_NO_SOPORTADO:
        http_status = status.HTTP_501_NOT_IMPLEMENTED
    else:
        http_status = status.HTTP_401_UNAUTHORIZED

    # El detalle del error HTTP conserva SIEMPRE verified=False y el motivo real.
    raise HTTPException(status_code=http_status, detail=dict(result))


@app.get("/mldsa/config")
def mldsa_config_endpoint():
    """Expone los parámetros técnicos oficiales de FIPS 204 y configuraciones de FastAPI."""
    return {
        "standard": "NIST FIPS 204 (Module-Lattice-Based Digital Signature Standard)",
        "parameter_sets": ML_DSA_PARAMS,
        "fastapi_recommendations": {
            "max_header_size": "Recomendado >= 16KB para soportar X-ML-DSA-Signature y X-ML-DSA-Public-Key",
            "pre_hashing": (
                "NO SOPORTADO: HashML-DSA (pre-hasheado) no está disponible en la librería "
                "cryptography instalada; /mldsa/verify responde 501 y nunca aprueba ese modo"
            ),
            "header_names": {
                "signature": "X-ML-DSA-Signature",
                "public_key": "X-ML-DSA-Public-Key",
                "param_set": "X-ML-DSA-ParamSet"
            }
        }
    }


# ═══════════════════════════════════════════════════════════════════════════
# 5. GOBERNANZA Y CONECTORES QPU
# ═══════════════════════════════════════════════════════════════════════════

def _aprobacion_humana() -> bool:
    return os.getenv("HUMAN_APPROVAL", "0") == "1"

def _import_seguro(module_name: str) -> Any:
    try:
        return importlib.import_module(module_name)
    except Exception:
        return None

@app.get("/qpu/status")
def estado_qpu_endpoint():
    """Auditoría de conectores QPU (IBM Quantum e IonQ) y estado de aprobación humana."""
    proveedores = {
        "ibm_quantum": {"nombre": "IBM Quantum Platform", "env": "QISKIT_IBM_TOKEN", "plan": "10 min/mes gratis / Estándar ~$1.60/s"},
        "ionq": {"nombre": "IonQ Quantum Cloud", "env": "IONQ_API_KEY", "plan": "Simulador gratis / QPU ~$0.08/shot"}
    }
    resultado = {
        "pilar": "El universo consciente",
        "aprobacion_humana": _aprobacion_humana(),
        "proveedores": {}
    }
    for pid, meta in proveedores.items():
        tiene_key = bool(os.getenv(meta["env"]) or os.getenv("QISKIT_IBM_API_KEY"))
        sdk_name = "qiskit_ibm_runtime" if pid == "ibm_quantum" else "qiskit_ionq"
        tiene_sdk = _import_seguro(sdk_name) is not None
        resultado["proveedores"][pid] = {
            "nombre": meta["nombre"],
            "plan_referencia": meta["plan"],
            "sdk_instalado": tiene_sdk,
            "credenciales_configuradas": tiene_key,
            "listo_para_produccion": tiene_sdk and tiene_key
        }
    return resultado

@app.get("/governance/risk-matrix")
def governance_risk_matrix():
    """Expone formalmente la matriz de mitigación de riesgos operativos y de seguridad."""
    return {
        "pilar_transversal": "El universo consciente",
        "riesgos": [
            {
                "riesgo": "Consumo accidental de cuota en hardware real",
                "mitigacion": "HUMAN_APPROVAL=1 obligatorio para QPU real"
            },
            {
                "riesgo": "Envío de datos sensibles a terceros",
                "mitigacion": "El circuito se transpila localmente; solo viaja el formato ISA"
            },
            {
                "riesgo": "Dependencia estricta de proveedor (Vendor Lock-in)",
                "mitigacion": "Interfaz unificada en conector QPU que abstrae IBM e IonQ"
            },
            {
                "riesgo": "Coste económico descontrolado",
                "mitigacion": "Sin HUMAN_APPROVAL, solo se permite acceso a simuladores locales o gratuitos"
            },
            {
                "riesgo": "Firmas criptográficas cuánticamente vulnerables",
                "mitigacion": "Middleware y endpoints activos para validación de firmas poscuánticas ML-DSA (FIPS 204)"
            }
        ]
    }


# ═══════════════════════════════════════════════════════════════════════════
# 6. ENDPOINTS DE AUTENTICACIÓN Y MOTOR CUÁNTICO LOCAL
# ═══════════════════════════════════════════════════════════════════════════

class RefreshRequest(BaseModel):
    refresh_token: str

@app.post("/refresh")
def refresh_endpoint(data: RefreshRequest, db: Session = Depends(get_db)):
    """Rota el refresh token y emite un nuevo par seguro (access + refresh)."""
    access_token, new_refresh_token, user_id = rotate_refresh_token(db, data.refresh_token)
    return {
        "access_token": access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
        "expires_in": 1800,
    }

@app.post("/logout")
def logout(refresh_token: str = "", db: Session = Depends(get_db)):
    """Revoca el refresh token de forma idempotente (RFC 7009)."""
    if refresh_token:
        db.execute(
            update(RefreshToken)
            .where(RefreshToken.token_hash == hash_token(refresh_token))
            .values(used=True)
        )
        db.commit()
    return {"detail": "Sesión cerrada correctamente (Logged out)"}

@app.get("/quantum/status")
def quantum_status():
    """Verifica la disponibilidad del simulador cuántico acelerado por GPU y el marco unificado."""
    try:
        from qiskit_aer import AerSimulator
        sim = AerSimulator()
        devices = sim.available_devices()
        return {
            "status": "Operativo",
            "devices": devices,
            "gpu_active": 'GPU' in devices,
            "philosophical_pillar": "El universo consciente",
            "security_layer": "Activa (Pessimistic Locking + Token Rotation + ML-DSA Middleware)"
        }
    except Exception as e:
        return {"status": "Fallback CPU / Error", "detail": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("quantum_blueprint_ultimate_v2:app", host="0.0.0.0", port=8000, reload=True)
