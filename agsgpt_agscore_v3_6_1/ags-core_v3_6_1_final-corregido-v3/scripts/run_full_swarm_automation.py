"""
Verificación automática integral del enjambre multiagente AGs-Core v3.6.1 + MEI-RIT
y del servicio resiliente FastAPI (Disyuntores, Respaldo y Prometheus).
Autoría: Lázaro López Paz (El Prat de Llobregat, Barcelona, España) e Inteligencia Artificial.
"""
from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import httpx
import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.api_resilience import create_app
from scripts.grid_voltage_sweep import run_grid_voltage_sweep
from scripts.license_header_audit import scan_repository
from src.algorithms.hybrid_optimizer import run_hybrid_optimization
from src.bots.repo_auditor import audit_csv_parameters, audit_markdown_tags


def verify_configs() -> dict:
    yaml_files = [
        ROOT / "deploy" / "docker-compose.yml",
        ROOT / "monitoring" / "prometheus.yml",
        ROOT / "monitoring" / "alert_rules.yml",
        ROOT / "monitoring" / "alertmanager.yml",
        ROOT / ".github" / "workflows" / "resilience-ci.yml",
    ]
    parsed = {}
    for yf in yaml_files:
        data = yaml.safe_load(yf.read_text(encoding="utf-8"))
        assert isinstance(data, dict), f"YAML inválido en {yf}"
        parsed[yf.name] = "OK"
    svc = (ROOT / "deploy" / "ags-core-api.service").read_text(encoding="utf-8")
    assert "[Unit]" in svc and "[Service]" in svc and "[Install]" in svc
    parsed["ags-core-api.service"] = "OK"
    dockerfile = (ROOT / "deploy" / "Dockerfile").read_text(encoding="utf-8")
    assert "app.api_resilience:app" in dockerfile
    parsed["Dockerfile"] = "OK"
    return parsed


async def verify_asgi_endpoints() -> dict:
    app = create_app()
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
        health = await client.get("/health")
        assert health.status_code == 200
        health_data = health.json()
        assert health_data["agents"]["total_declared_agents"] == 121

        orch = await client.post(
            "/v1/orchestrate",
            json={"group_id": "specialized_swarm", "prompt": "Comprobación en vivo MEI-RIT"},
        )
        assert orch.status_code == 200
        orch_data = orch.json()

        metrics_resp = await client.get("/metrics")
        assert metrics_resp.status_code == 200
        assert "ags_llm_requests_total" in metrics_resp.text
        assert "ags_circuit_breaker_state" in metrics_resp.text

    return {
        "asgi_http_ok": True,
        "total_declared_agents": health_data["agents"]["total_declared_agents"],
        "orchestrate_group": orch_data["group"],
        "provider_used": orch_data["provider_used"],
        "metrics_bytes": len(metrics_resp.text),
    }


def main() -> None:
    lic = scan_repository(ROOT)
    csv_rep = audit_csv_parameters(ROOT / "data" / "parametros_simbolicos.csv")
    report = {
        "ORQ-01_configuraciones": verify_configs(),
        "QMETA-02_CHEMBIO-03_barrido": {
            "puntos_800V_1500V": len(run_grid_voltage_sweep()),
            "estado": "OK",
        },
        "ALGMATH-04_optimizador": {
            "convergido": run_hybrid_optimization(tol_x=1e-4, tol_j=1e-4)["converged"],
            "modo_cuantico": "simulacion_hibrida",
        },
        "BOT-GITHUB-05_auditoria": {
            "licencias_ok": lic["ok"],
            "archivos_escaneados": lic["files_scanned"],
            "csv_ok": csv_rep["ok"],
            "etiquetas_compendio": audit_markdown_tags(ROOT / "docs" / "compendio_ecuaciones.md"),
        },
        "ENDPOINTS_FASTAPI_RESILIENCIA": asyncio.run(verify_asgi_endpoints()),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
