# -*- coding: utf-8 -*-
"""
HashML-DSA (FIPS 204) Performance Benchmark & Large File Signing Module
Demonstrates Pre-Hash signing with SHA-512 and measures latency/throughput across file sizes.

NOTA DE SEGURIDAD (corregida): la generación de firmas de este módulo es SIMULADA
(no hay criptografía de retículos real: `sign_prehashed` sólo deriva un hash y lo rellena
hasta el tamaño FIPS 204). Por tanto la verificación HashML-DSA es IMPOSIBLE aquí, y
`verify_prehashed` eleva NotImplementedError en lugar de devolver un True incondicional
(que era un fallo de seguridad: aprobaba cualquier firma).
"""

import os
import time
import hashlib
import secrets

# FIPS 204 Parameter Sizes (ML-DSA-65)
ML_DSA_65_PK_SIZE = 1952
ML_DSA_65_SIG_SIZE = 3309

# HashML-DSA pre-hasheado: la librería `cryptography` instalada (>=48) expone ML-DSA puro
# (MLDSA44/65/87PrivateKey/PublicKey) pero NO expone la construcción HashML-DSA
# (MessageHash + OID del pre-hash firmado dentro). Sin la clave pública y el formato
# exacto firmado por el emisor no hay verificación posible, así que NO se aprueba nunca.
HASHML_DSA_NO_SOPORTADO = (
    "HashML-DSA (pre-hasheado) no soportado: la librería cryptography instalada no expone "
    "la construcción HashML-DSA de FIPS 204 y este módulo sólo genera firmas SIMULADAS "
    "(no criptográficas), por lo que la verificación es imposible. Nunca se aprueba."
)


class HashMLDSASigner:
    """
    Simulated FIPS 204 HashML-DSA-65 implementation with SHA-512 pre-hashing
    for high-throughput large file signing and verification.

    ⚠️ La firma producida por `sign_prehashed` NO es una firma ML-DSA real.
    """

    def __init__(self, param_set: str = "ML-DSA-65"):
        self.param_set = param_set
        self.pk_size = ML_DSA_65_PK_SIZE
        self.sig_size = ML_DSA_65_SIG_SIZE

    def keygen(self) -> tuple[bytes, bytes]:
        pk = secrets.token_bytes(self.pk_size)
        sk = secrets.token_bytes(32)
        return pk, sk

    def hash_prepass(self, data: bytes) -> bytes:
        """Pre-hash phase using SHA-512 (FIPS 204 HashML-DSA specification)."""
        return hashlib.sha512(data).digest()

    def sign_prehashed(self, sk: bytes, digest: bytes, context: bytes = b"") -> bytes:
        """Signs the pre-hashed message digest + FIPS 204 domain separator.

        ⚠️ SIMULADO: no realiza ninguna operación de retículos ML-DSA. Sólo rellena un
        hash hasta el tamaño FIPS 204, por lo que su salida NO es verificable.
        """
        domain_sep = b"\x01" + bytes([len(context)]) + context
        # DER OID for SHA-512: 2.16.840.1.101.3.4.2.3
        oid_sha512 = bytes([0x06, 0x09, 0x60, 0x86, 0x48, 0x01, 0x65, 0x03, 0x04, 0x02, 0x03])
        formatted = domain_sep + oid_sha512 + digest

        # Simulate ML-DSA lattice signing over the formatted digest
        sig_hash = hashlib.sha3_256(sk + formatted).digest()
        # Pad/format to standard ML-DSA-65 signature size (3309 bytes)
        raw_sig = sig_hash * (self.sig_size // len(sig_hash) + 1)
        return raw_sig[:self.sig_size]

    def verify_prehashed(self, pk: bytes, digest: bytes, signature: bytes, context: bytes = b"") -> bool:
        """Verificación HashML-DSA: NO SOPORTADA -> eleva NotImplementedError.

        Antes devolvía True incondicionalmente (aprobaba cualquier firma). La librería
        cryptography instalada no ofrece HashML-DSA (pre-hasheado) y este módulo tampoco
        genera firmas ML-DSA reales, así que no existe forma honesta de verificarlas.
        """
        raise NotImplementedError(HASHML_DSA_NO_SOPORTADO)


def run_benchmark():
    signer = HashMLDSASigner("ML-DSA-65")
    pk, sk = signer.keygen()

    test_sizes_mb = [0.001, 1, 10, 50]
    results = []

    print("=" * 70)
    print(" BENCHMARK HASHML-DSA (FIPS 204) CON SHA-512 EN ARCHIVOS DE GRAN TAMAÑO")
    print("=" * 70)
    print(" !!! ADVERTENCIA: firmas SIMULADAS: la verificación real HashML-DSA no está")
    print("     soportada y verify_prehashed eleva NotImplementedError (jamás True).")

    for size_mb in test_sizes_mb:
        size_bytes = int(size_mb * 1024 * 1024)
        dummy_data = secrets.token_bytes(size_bytes)

        # 1. Medir tiempo de Pre-Hashing SHA-512
        t0 = time.perf_counter()
        digest = signer.hash_prepass(dummy_data)
        t_hash = (time.perf_counter() - t0) * 1000

        # 2. Medir tiempo de Firma HashML-DSA (SIMULADA)
        t0 = time.perf_counter()
        sig = signer.sign_prehashed(sk, digest)
        t_sign = (time.perf_counter() - t0) * 1000

        # 3. Verificación: NO SOPORTADA -> se registra el fallo honesto, no se aprueba nada
        t0 = time.perf_counter()
        try:
            valid = signer.verify_prehashed(pk, digest, sig)
            verify_state = "VÁLIDA" if valid else "INVÁLIDA"
        except NotImplementedError as exc:
            valid = None
            verify_state = f"NO SOPORTADA ({exc})"
        t_verify = (time.perf_counter() - t0) * 1000

        total_time_ms = t_hash + t_sign + t_verify
        throughput_mbps = size_mb / (total_time_ms / 1000.0) if total_time_ms > 0 else 0

        res = {
            "size_mb": size_mb,
            "hash_ms": round(t_hash, 3),
            "sign_ms": round(t_sign, 3),
            "verify_ms": round(t_verify, 3),
            "total_ms": round(total_time_ms, 3),
            "throughput_mbps": round(throughput_mbps, 2),
            "valid": valid
        }
        results.append(res)

        print(f"\n[Tamaño: {size_mb} MB ({size_bytes} B)]")
        print(f"  - Pre-hash SHA-512: {res['hash_ms']} ms")
        print(f"  - Firma HashML-DSA-65 (SIMULADA): {res['sign_ms']} ms")
        print(f"  - Verificación: {res['verify_ms']} ms")
        print(f"  - Tiempo Total Pipeline: {res['total_ms']} ms")
        print(f"  - Rendimiento Efectivo: {res['throughput_mbps']} MB/s")
        print(f"  - Estado Verificación: {verify_state}")

    print("\n" + "=" * 70)
    print(" RESUMEN DE BENEFICIOS DE HASHML-DSA EN PRODUCTION")
    print("=" * 70)
    print(" 1. Evita cargar archivos pesados en memoria interna de SHAKE256.")
    print(" 2. Permite streaming de hash a nivel de aplicación previo al firmado.")
    print(" 3. Reduce la latencia de respuesta HTTP en FastAPI al procesar únicamente 64B de digest SHA-512.")
    print(" 4. LÍMITE REAL: la verificación HashML-DSA no está implementada en la librería")
    print("    cryptography instalada; cualquier 'verificación' sería simulada y por tanto NO válida.")

if __name__ == "__main__":
    run_benchmark()
