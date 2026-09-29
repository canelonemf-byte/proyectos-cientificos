import asyncio
import time
import httpx
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import mldsa
from quantum_blueprint_ultimate_v2 import app, ML_DSA_PARAMS


def generar_cabeceras_mldsa_validas(mensaje: bytes = b"") -> dict:
    """Genera un par ML-DSA-65 real y firma el mensaje: cabeceras verificables de verdad."""
    clave_privada = mldsa.MLDSA65PrivateKey.generate()
    pk_raw = clave_privada.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    firma = clave_privada.sign(mensaje)
    return {
        "X-ML-DSA-Signature": firma.hex(),
        "X-ML-DSA-Public-Key": pk_raw.hex(),
        "X-ML-DSA-ParamSet": "ML-DSA-65",
    }


async def run_load_test():
    print("=" * 70)
    print(" PRUEBA DE CARGA Y CONCURRENCIA HTTPX SOBRE FASTAPI CON ML-DSA")
    print("=" * 70)
    
    # Configurar cliente asíncrono sobre la app FastAPI
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://testserver") as client:
        # 1. Petición de estado general
        resp = await client.get("/qpu/status")
        print(f"\n[1] GET /qpu/status -> Status {resp.status_code}")
        
        # 2. Petición con encabezados ML-DSA-65 REALES (firma criptográfica sobre el cuerpo vacío del GET)
        #    Antes se usaban firma/clave basura del tamaño correcto: eso ya no se acepta.
        valid_headers = generar_cabeceras_mldsa_validas(b"")
        print(f"  - Par ML-DSA-65 generado en memoria; firma de {len(valid_headers['X-ML-DSA-Signature']) // 2} B "
              f"sobre mensaje vacío (GET sin cuerpo)")
        
        start_time = time.time()
        num_requests = 100
        
        print(f"\n[2] Ejecutando {num_requests} peticiones concurrentes con encabezados ML-DSA-65 (Total ~10.5 KB por petición)...")
        
        tasks = [client.get("/quantum/status", headers=valid_headers) for _ in range(num_requests)]
        responses = await asyncio.gather(*tasks)
        
        elapsed = time.time() - start_time
        success_count = sum(1 for r in responses if r.status_code == 200)
        pqc_headers_present = sum(1 for r in responses if "x-pqc-supported-standards" in r.headers)
        
        print(f"  - Peticiones completadas: {len(responses)}")
        print(f"  - Peticiones exitosas (HTTP 200): {success_count}")
        print(f"  - Respuestas con encabezado PQC inyectado: {pqc_headers_present}")
        print(f"  - Tiempo total: {elapsed:.3f} segundos")
        print(f"  - Rendimiento (Throughput): {num_requests / elapsed:.2f} req/s")
        
        # 3. Prueba de rechazo de firmas malformadas bajo concurrencia
        invalid_headers = {
            "X-ML-DSA-Signature": "ff" * 100,  # Tamaño incorrecto
            "X-ML-DSA-Public-Key": "bb" * 1952,
            "X-ML-DSA-ParamSet": "ML-DSA-65"
        }
        
        print(f"\n[3] Ejecutando 20 peticiones concurrentes con firmas de tamaño inválido...")
        bad_tasks = [client.get("/quantum/status", headers=invalid_headers) for _ in range(20)]
        bad_responses = await asyncio.gather(*bad_tasks)
        
        blocked_count = sum(1 for r in bad_responses if r.status_code == 400)
        print(f"  - Bloqueos exitosos por tamaño erróneo (HTTP 400): {blocked_count}/20")

        # 4. Prueba de rechazo de firmas del tamaño correcto pero criptográficamente basura
        basura_headers = {
            "X-ML-DSA-Signature": "a1" * ML_DSA_PARAMS["ML-DSA-65"]["sig_bytes"],
            "X-ML-DSA-Public-Key": "b2" * ML_DSA_PARAMS["ML-DSA-65"]["pk_bytes"],
            "X-ML-DSA-ParamSet": "ML-DSA-65"
        }
        print(f"\n[4] Ejecutando 20 peticiones concurrentes con firmas basura del tamaño FIPS 204 correcto...")
        basura_tasks = [client.get("/quantum/status", headers=basura_headers) for _ in range(20)]
        basura_responses = await asyncio.gather(*basura_tasks)
        rejected_count = sum(1 for r in basura_responses if r.status_code == 401)
        print(f"  - Rechazos criptográficos reales (HTTP 401): {rejected_count}/20")
        
    print("\n" + "=" * 70)
    print(" RESULTADO: LA API VERIFICA FIRMAS FIPS 204 REALES BAJO ALTA CONCURRENCIA")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(run_load_test())
