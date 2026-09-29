# -*- coding: utf-8 -*-
"""
Pruebas de la verificación CRIPTOGRÁFICA REAL de firmas ML-DSA (FIPS 204).

Cubren:
  (a) firma válida                       -> verified=True
  (b) firma alterada                     -> verified=False
  (c) mensaje alterado                   -> verified=False
  (d) longitudes incorrectas             -> verified=False
  (e) pre_hashed=True (HashML-DSA)       -> nunca True (ni en la función ni en el endpoint)
  (f) la clave pública viaja como RAW y se reconstruye bien (135 bytes de prefijo SPKI DER
      + longitud raw exacta por conjunto de parámetros)

Las claves se generan dentro del propio test con `cryptography`; no hay claves fijas.
"""

import os
import sys
import unittest

# Permite ejecutar este archivo directamente, además del descubrimiento desde la raíz.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import mldsa
from fastapi.testclient import TestClient

import hash_mldsa_benchmark
from quantum_blueprint_ultimate_v2 import (
    ML_DSA_PARAMS,
    ML_DSA_SPKI_PREFIXES,
    app,
    mock_mldsa_verification_engine_NO_SEGURA,
    verify_mldsa_signature,
)

#: Conjuntos de parámetros de FIPS 204 con su clase de clave privada en `cryptography`.
CLASES_ML_DSA = {
    "ML-DSA-44": mldsa.MLDSA44PrivateKey,
    "ML-DSA-65": mldsa.MLDSA65PrivateKey,
    "ML-DSA-87": mldsa.MLDSA87PrivateKey,
}


def generar_par_mldsa(param_set: str) -> tuple[bytes, object, bytes]:
    """Genera un par ML-DSA real y devuelve (clave pública RAW, clave privada, prefijo SPKI)."""
    clave_privada = CLASES_ML_DSA[param_set].generate()
    pk_raw = clave_privada.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    return pk_raw, clave_privada, ML_DSA_SPKI_PREFIXES[param_set]


def firmar(param_set: str, mensaje: bytes):
    """Genera claves ML-DSA reales y firma el mensaje: devuelve (pk_raw, firma)."""
    pk_raw, clave_privada, _ = generar_par_mldsa(param_set)
    return pk_raw, clave_privada.sign(mensaje)


class TestVerificacionRealMLDSA(unittest.TestCase):
    """Verificación real (a) válida, (b) firma alterada, (c) mensaje alterado, (d) longitudes."""

    def test_00_la_clave_publica_es_raw_del_tamano_fips204(self):
        """(f) La clave pública se extrae como RAW con la longitud exacta de la Tabla 2."""
        for param_set, esperado in ML_DSA_PARAMS.items():
            with self.subTest(param_set=param_set):
                pk_raw, _, prefijo = generar_par_mldsa(param_set)
                self.assertEqual(len(pk_raw), esperado["pk_bytes"])
                self.assertEqual(len(prefijo), 22, "el prefijo SPKI DER debe tener 22 bytes")

    def test_00b_la_clave_raw_se_reconstruye_con_el_prefijo_spki(self):
        """(f) prefijo SPKI DER + clave RAW reconstruye la misma clave (misma raw al re-exportar)."""
        for param_set in ML_DSA_PARAMS:
            with self.subTest(param_set=param_set):
                pk_raw, _, prefijo = generar_par_mldsa(param_set)
                reconstruida = serialization.load_der_public_key(prefijo + pk_raw)
                pk_reconstruida = reconstruida.public_bytes(
                    serialization.Encoding.Raw, serialization.PublicFormat.Raw
                )
                self.assertEqual(pk_raw, pk_reconstruida)

    def test_00c_el_prefijo_spki_esta_amarrado_a_su_param_set(self):
        """(f) Un prefijo de otro conjunto de parámetros no carga la clave (amarre OID <-> tamaño)."""
        pk_raw_44, _, _ = generar_par_mldsa("ML-DSA-44")
        with self.assertRaises(ValueError):
            serialization.load_der_public_key(ML_DSA_SPKI_PREFIXES["ML-DSA-65"] + pk_raw_44)

    def test_01_firma_valida_es_aceptada(self):
        """(a) Firma válida -> verified=True."""
        mensaje = b"Mensaje legitimo firmado con ML-DSA-65"
        pk_raw, firma = firmar("ML-DSA-65", mensaje)
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, firma, mensaje)
        self.assertTrue(resultado["verified"], resultado)
        self.assertNotIn("error", resultado)
        self.assertEqual(resultado["parameter_set"], "ML-DSA-65")

    def test_01b_firma_valida_en_los_tres_conjuntos_de_parametros(self):
        """(a) Firma válida en ML-DSA-44, 65 y 87 -> verified=True en los tres."""
        for param_set in CLASES_ML_DSA:
            with self.subTest(param_set=param_set):
                mensaje = f"payload de prueba para {param_set}".encode("utf-8")
                pk_raw, firma = firmar(param_set, mensaje)
                resultado = verify_mldsa_signature(param_set, pk_raw, firma, mensaje)
                self.assertTrue(resultado["verified"], resultado)
                self.assertEqual(resultado["public_key_size_bytes"], ML_DSA_PARAMS[param_set]["pk_bytes"])
                self.assertEqual(resultado["signature_size_bytes"], ML_DSA_PARAMS[param_set]["sig_bytes"])

    def test_02_firma_alterada_es_rechazada(self):
        """(b) Un solo bit cambiado en la firma -> verified=False (InvalidSignature)."""
        mensaje = b"payload que no debe aceptarse con firma manipulada"
        pk_raw, firma = firmar("ML-DSA-65", mensaje)
        firma_alterada = bytearray(firma)
        firma_alterada[0] ^= 0x01
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, bytes(firma_alterada), mensaje)
        self.assertFalse(resultado["verified"], resultado)
        self.assertEqual(resultado["error_code"], "error_verificacion")
        self.assertIn("InvalidSignature", resultado["error"])

    def test_02b_firma_aleatoria_del_tamano_correcto_es_rechazada(self):
        """(b) Firma aleatoria de longitud correcta (lo que el stub aprobaba) -> verified=False.

        Éste es exactamente el caso que el stub NO_SEGURO aprobaba: mismos tamaños que
        FIPS 204 pero contenido sin valor criptográfico.
        """
        mensaje = b"payload con firma basura del tamano correcto"
        pk_raw, _ = firmar("ML-DSA-65", mensaje)
        firma_basura = b"\xa5" * ML_DSA_PARAMS["ML-DSA-65"]["sig_bytes"]
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, firma_basura, mensaje)
        self.assertFalse(resultado["verified"], resultado)
        self.assertEqual(resultado["error_code"], "error_verificacion")

    def test_03_mensaje_alterado_es_rechazado(self):
        """(c) Mensaje modificado -> verified=False."""
        pk_raw, firma = firmar("ML-DSA-65", b"mensaje original")
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, firma, b"mensaje alterado")
        self.assertFalse(resultado["verified"], resultado)
        self.assertEqual(resultado["error_code"], "error_verificacion")

    def test_03b_clave_publica_ajena_es_rechazada(self):
        """(c bis) Firma válida verificada con OTRA clave pública -> verified=False."""
        mensaje = b"mensaje firmado por una clave y verificado con otra"
        _, firma = firmar("ML-DSA-65", mensaje)
        pk_otra, _, _ = generar_par_mldsa("ML-DSA-65")
        resultado = verify_mldsa_signature("ML-DSA-65", pk_otra, firma, mensaje)
        self.assertFalse(resultado["verified"], resultado)

    def test_04_longitudes_incorrectas_son_rechazadas(self):
        """(d) Clave pública y firma con tamaños erróneos -> verified=False con error de tamaño."""
        mensaje = b"mensaje"
        pk_raw, firma = firmar("ML-DSA-65", mensaje)

        casos = {
            "pk_corta": (pk_raw[:-1], firma, "pk"),
            "pk_larga": (pk_raw + b"\x00", firma, "pk"),
            "sig_corta": (pk_raw, firma[:-1], "sig"),
            "sig_larga": (pk_raw, firma + b"\x00", "sig"),
            "pk_vacia": (b"", firma, "pk"),
            "sig_vacia": (pk_raw, b"", "sig"),
        }
        for nombre, (pk_caso, sig_caso, _) in casos.items():
            with self.subTest(caso=nombre):
                resultado = verify_mldsa_signature("ML-DSA-65", pk_caso, sig_caso, mensaje)
                self.assertFalse(resultado["verified"], resultado)
                self.assertEqual(resultado["error_code"], "error_tamano")
                self.assertIn("Tamaño de", resultado["error"])

    def test_04b_conjunto_de_parametros_desconocido(self):
        """(d bis) Conjunto de parámetros no estandarizado -> verified=False, sin excepción."""
        pk_raw, firma = firmar("ML-DSA-65", b"m")
        resultado = verify_mldsa_signature("ML-DSA-999", pk_raw, firma, b"m")
        self.assertFalse(resultado["verified"], resultado)
        self.assertEqual(resultado["error_code"], "error_parametros")

    def test_04c_clave_publica_del_tamano_correcto_pero_en_otro_conjunto(self):
        """(d ter) Clave/firma de ML-DSA-44 evaluadas como ML-DSA-87 -> error de tamaño."""
        pk_raw, firma = firmar("ML-DSA-44", b"m")
        resultado = verify_mldsa_signature("ML-DSA-87", pk_raw, firma, b"m")
        self.assertFalse(resultado["verified"], resultado)
        self.assertEqual(resultado["error_code"], "error_tamano")

    def test_05_pre_hashed_nunca_devuelve_true(self):
        """(e) pre_hashed=True -> verified=False SIEMPRE, con motivo explícito."""
        mensaje = b"digest pre-hasheado simulado"
        pk_raw, firma = firmar("ML-DSA-65", mensaje)
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, firma, mensaje, pre_hashed=True)
        self.assertIs(resultado["verified"], False, resultado)
        self.assertEqual(resultado["error_code"], "prehash_no_soportado")
        self.assertIn("HashML-DSA", resultado["error"])
        self.assertIn("no soportado", resultado["error"].lower())

    def test_05b_pre_hashed_falla_antes_de_cualquier_verificacion(self):
        """(e bis) Con pre_hashed=True y tamaños válidos jamás se llega a verificar (nunca True)."""
        pk_raw = b"\x00" * ML_DSA_PARAMS["ML-DSA-65"]["pk_bytes"]
        firma = b"\x00" * ML_DSA_PARAMS["ML-DSA-65"]["sig_bytes"]
        resultado = verify_mldsa_signature("ML-DSA-65", pk_raw, firma, b"cualquiera", pre_hashed=True)
        self.assertIs(resultado["verified"], False, resultado)

    def test_06_el_stub_retirado_no_puede_aprobar_nada(self):
        """El stub histórico fue retirado: invocarlo eleva RuntimeError (no devuelve True)."""
        with self.assertRaises(RuntimeError) as ctx:
            mock_mldsa_verification_engine_NO_SEGURA("ML-DSA-65", b"", b"", b"", False)
        self.assertIn("retirada", str(ctx.exception))


class TestVerifyPrehashedBenchmarkNoSoportado(unittest.TestCase):
    """hash_mldsa_benchmark.verify_prehashed ya no devuelve True incondicional."""

    def test_verify_prehashed_eleva_NotImplementedError(self):
        firmante = hash_mldsa_benchmark.HashMLDSASigner("ML-DSA-65")
        pk, sk = firmante.keygen()
        digest = firmante.hash_prepass(b"contenido de prueba")
        firma = firmante.sign_prehashed(sk, digest)
        with self.assertRaises(NotImplementedError) as ctx:
            firmante.verify_prehashed(pk, digest, firma)
        self.assertIn("HashML-DSA", str(ctx.exception))


class TestEndpointVerifyMLDSA(unittest.TestCase):
    """El endpoint POST /mldsa/verify realiza verificación real y responde en consecuencia."""

    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def _payload(self, pk_raw: bytes, firma: bytes, mensaje: str, param_set: str = "ML-DSA-65", pre_hashed: bool = False) -> dict:
        return {
            "parameter_set": param_set,
            "public_key_hex": pk_raw.hex(),
            "signature_hex": firma.hex(),
            "payload": mensaje,
            "pre_hashed": pre_hashed,
        }

    def test_01_endpoint_firma_valida_responde_200(self):
        """(a) vía HTTP: 200 y verified=True."""
        mensaje = "Mensaje de prueba ML-DSA con acentos: ñ-áéíóú."
        pk_raw, firma = firmar("ML-DSA-65", mensaje.encode("utf-8"))
        with self.client as client:
            response = client.post("/mldsa/verify", json=self._payload(pk_raw, firma, mensaje))
        self.assertEqual(response.status_code, 200, response.text)
        cuerpo = response.json()
        self.assertIs(cuerpo["verified"], True, cuerpo)
        self.assertEqual(cuerpo["parameter_set"], "ML-DSA-65")

    def test_02_endpoint_firma_alterada_responde_401(self):
        """(b) vía HTTP: firma manipulada -> 401 y verified=False, sin aprobar nada."""
        mensaje = "Mensaje de prueba ML-DSA"
        pk_raw, firma = firmar("ML-DSA-65", mensaje.encode("utf-8"))
        firma_alterada = bytearray(firma)
        firma_alterada[-1] ^= 0x80
        with self.client as client:
            response = client.post("/mldsa/verify", json=self._payload(pk_raw, bytes(firma_alterada), mensaje))
        self.assertEqual(response.status_code, 401, response.text)
        self.assertIs(response.json()["detail"]["verified"], False)

    def test_03_endpoint_mensaje_alterado_responde_401(self):
        """(c) vía HTTP: payload distinto del firmado -> 401."""
        pk_raw, firma = firmar("ML-DSA-65", b"mensaje original")
        with self.client as client:
            response = client.post("/mldsa/verify", json=self._payload(pk_raw, firma, "mensaje alterado"))
        self.assertEqual(response.status_code, 401, response.text)

    def test_04_endpoint_longitudes_incorrectas_responde_400(self):
        """(d) vía HTTP: tamaños no conformes a FIPS 204 -> 400."""
        pk_raw, firma = firmar("ML-DSA-65", b"m")
        payload = {
            "parameter_set": "ML-DSA-65",
            "public_key_hex": pk_raw.hex(),
            "signature_hex": "1234567890abcdef",
            "payload": "m",
            "pre_hashed": False,
        }
        with self.client as client:
            response = client.post("/mldsa/verify", json=payload)
        self.assertEqual(response.status_code, 400, response.text)
        self.assertIn("Tamaño de firma no válido", response.text)

    def test_05_endpoint_pre_hashed_responde_501_y_nunca_aprueba(self):
        """(e) vía HTTP: HashML-DSA pre-hasheado -> 501 (no soportado), jamás verified=True."""
        mensaje = "digest pre-hasheado"
        pk_raw, firma = firmar("ML-DSA-65", mensaje.encode("utf-8"))
        with self.client as client:
            response = client.post("/mldsa/verify", json=self._payload(pk_raw, firma, mensaje, pre_hashed=True))
        self.assertEqual(response.status_code, 501, response.text)
        detalle = response.json()["detail"]
        self.assertIs(detalle["verified"], False)
        self.assertEqual(detalle["error_code"], "prehash_no_soportado")

    def test_06_endpoint_parametro_desconocido_responde_400(self):
        """(d bis) vía HTTP: conjunto de parámetros desconocido -> 400 (no 500)."""
        pk_raw, firma = firmar("ML-DSA-65", b"m")
        with self.client as client:
            response = client.post("/mldsa/verify", json=self._payload(pk_raw, firma, "m", param_set="ML-DSA-999"))
        self.assertEqual(response.status_code, 400, response.text)
        self.assertIn("no reconocido", response.text)

    def test_07_endpoint_hex_invalido_responde_400(self):
        """Robustez: hex corrupto -> 400 con mensaje claro."""
        payload = {
            "parameter_set": "ML-DSA-65",
            "public_key_hex": "Z" * 3904,
            "signature_hex": "b" * 6618,
            "payload": "m",
            "pre_hashed": False,
        }
        with self.client as client:
            response = client.post("/mldsa/verify", json=payload)
        self.assertEqual(response.status_code, 400, response.text)
        self.assertIn("hexadecimal", response.text)


class TestMiddlewareVerificacionReal(unittest.TestCase):
    """El middleware de cabeceras ya no se conforma con los tamaños: verifica la firma."""

    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_01_cabeceras_con_firma_valida_pasan(self):
        """Cabeceras ML-DSA correctas (firma sobre el cuerpo vacío del GET) -> 200."""
        pk_raw, firma = firmar("ML-DSA-65", b"")
        headers = {
            "X-ML-DSA-Signature": firma.hex(),
            "X-ML-DSA-Public-Key": pk_raw.hex(),
            "X-ML-DSA-ParamSet": "ML-DSA-65",
        }
        with self.client as client:
            response = client.get("/qpu/status", headers=headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertIn("X-PQC-Supported-Standards", response.headers)

    def test_02_cabeceras_con_firma_basura_son_rechazadas(self):
        """El caso que antes pasaba (firma basura del tamaño correcto) ahora responde 401."""
        headers = {
            "X-ML-DSA-Signature": "a0" * ML_DSA_PARAMS["ML-DSA-65"]["sig_bytes"],
            "X-ML-DSA-Public-Key": "b0" * ML_DSA_PARAMS["ML-DSA-65"]["pk_bytes"],
            "X-ML-DSA-ParamSet": "ML-DSA-65",
        }
        with self.client as client:
            response = client.get("/qpu/status", headers=headers)
        self.assertEqual(response.status_code, 401, response.text)

    def test_03_cabeceras_con_pre_hashed_responden_501(self):
        """HashML-DSA en cabeceras -> 501, nunca 200."""
        pk_raw, firma = firmar("ML-DSA-65", b"")
        headers = {
            "X-ML-DSA-Signature": firma.hex(),
            "X-ML-DSA-Public-Key": pk_raw.hex(),
            "X-ML-DSA-ParamSet": "ML-DSA-65",
            "X-ML-DSA-Pre-Hashed": "true",
        }
        with self.client as client:
            response = client.get("/qpu/status", headers=headers)
        self.assertEqual(response.status_code, 501, response.text)


if __name__ == "__main__":
    unittest.main()
