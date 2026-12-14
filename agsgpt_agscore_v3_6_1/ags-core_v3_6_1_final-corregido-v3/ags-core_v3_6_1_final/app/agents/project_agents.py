"""Un ProjectAgent por repositorio, generado desde el manifiesto de proyectos.

Conocimiento: README/docs/código del repo indexados en local (TF-IDF + palabras clave).
Herramientas: las físicas de ags_local que encajan con el proyecto (campo "tools").
No usa LLM: devuelve pasajes con su archivo de origen y, si aplica, un cálculo local.
"""

from __future__ import annotations

import asyncio
from typing import Any

from base_agent import BaseAgent
from registry import all_agents, register

from projects.knowledge import get_index, plain
from projects.manifest import load_manifest

_CHECK_WORDS: dict[str, tuple[str, ...]] = {
    "license_check": ("licencia", "copyright", "plagio", "atribucion", "derechos"),
    "missing_pieces": ("que falta", "falta", "pendiente", "missing"),
    "review_claims": ("afirmaciones", "sin respaldo", "unsupported", "revisa"),
}


class ProjectAgent(BaseAgent):
    """Agente documental y de cálculo local vinculado a un proyecto del manifiesto."""

    domain: str = "project"
    preferred_model: str = "local_knowledge"
    fallback_models: list[str] = []
    project: dict[str, Any] = {}

    @property
    def system_prompt(self) -> str:
        pid = self.project.get("id", "desconocido")
        url = self.project.get("url", "")
        return (
            f"Agente especializado del proyecto {pid} ({url}). "
            "Responde solo con pasajes de sus documentos y cálculos locales; no inventa."
        )

    def _check_kind(self, task: str) -> str | None:
        t = plain(task)
        for kind, words in _CHECK_WORDS.items():
            if any(w in t for w in words):
                return kind
        return None

    def answer(self, task: str, k: int = 4) -> dict[str, Any]:
        pid = self.project["id"]
        kind = self._check_kind(task)
        if kind:
            try:
                from supervisor import get_supervisor

                res = get_supervisor().run_task({"id": 0, "project": pid, "kind": kind})
                summary = res["summary"]
                out = (
                    f"[{pid}] revisión {kind}: {summary['findings']} hallazgos "
                    f"(alta {summary['counts']['high']}, media {summary['counts']['medium']}). "
                    f"Informe: {res['report_path']}"
                )
                return {
                    "output": out,
                    "status": "ok",
                    "report": res["report_path"],
                    "sources": [],
                    "tool": None,
                }
            except Exception as exc:
                return {
                    "output": f"[{pid}] error ejecutando revisión {kind}: {exc}",
                    "status": "error",
                    "sources": [],
                    "tool": None,
                }

        parts: list[str] = []
        tool: str | None = None

        if self.project.get("tools"):
            try:
                from ags_local import get_engine

                eng = get_engine()
                for tid in self.project["tools"]:
                    hit = eng.registry.match_tool(tid, task)
                    if hit:
                        tool = f"{tid}.{hit[0]}"
                        parts.append(f"[cálculo local {tool}]\n{hit[1](task)}")
                        break
            except Exception as exc:
                parts.append(f"[{pid}] aviso: herramienta local no disponible ({exc}).")

        hits: list[dict[str, Any]] = []
        try:
            hits = get_index().search(pid, task, k)
            for h in hits:
                parts.append(f"[{h['file']} · score {h['score']}]\n{h['text'][:700]}")
        except Exception as exc:
            parts.append(f"[{pid}] error consultando índice documental: {exc}")

        if not parts:
            parts.append(f"[{pid}] no hay pasajes relevantes en la documentación del proyecto.")

        return {
            "output": "\n\n".join(parts),
            "status": "ok" if (hits or tool) else "no_match",
            "sources": [h["file"] for h in hits],
            "tool": tool,
        }

    async def run(
        self, task: str, context: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        _ = context
        res = await asyncio.to_thread(self.answer, task)
        has_tool = bool(res.get("tool"))
        return {
            "agent": self.name,
            "domain": self.domain,
            "model_used": self.preferred_model,
            "project": self.project["id"],
            **res,
            "evidencia": "E1_calculo_local" if has_tool else "E0_documental",
            "es_evidencia": has_tool,
        }


def agent_name(pid: str) -> str:
    return "proj_" + pid.replace("-", "_")


def build_agents(manifest: dict[str, Any] | None = None) -> list[str]:
    names: list[str] = []
    registered = all_agents()
    data = manifest or load_manifest()
    for p in data.get("projects", []):
        name = agent_name(p["id"])
        if name in registered:
            names.append(name)
            continue
        desc = (
            p.get("description") or p.get("summary") or p.get("name") or p["id"]
        )[:160]
        cls = type(
            f"Project_{p['id'].replace('-', '_')}",
            (ProjectAgent,),
            {
                "name": name,
                "project": dict(p),
                "description": f"Proyecto {p['id']}: {desc}",
                "__module__": __name__,
            },
        )
        register(cls)
        names.append(cls.name)
    return names


PROJECT_AGENTS = build_agents()