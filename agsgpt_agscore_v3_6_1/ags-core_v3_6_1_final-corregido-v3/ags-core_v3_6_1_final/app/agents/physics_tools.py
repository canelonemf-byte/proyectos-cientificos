"""Agentes deterministas por proyecto: usan las herramientas físicas locales, sin LLM."""

from __future__ import annotations

import asyncio
from typing import Any

from ags_local import get_engine
from base_agent import BaseAgent
from registry import register

_DESCR: dict[str, str] = {
    "zero_a": "Amoniaco verde (NH3): produccion, energia Haber-Bosch, MW para objetivo",
    "neuroglyq": "Neuromodulacion tDCS: densidad de corriente y protocolo",
    "d3he_tokamak": "Fusion D-He3: energia por reaccion, producto triple, densidad objetivo",
    "mei_rit": "Propulsor de yodo: Isp/empuje, corrosion Faraday, empuje objetivo",
    "q_matrix": "Sensores NV/ODMR: Zeeman, contraste, sensibilidad magnetica",
    "ecosistema": "Balance energetico del ecosistema integrado",
}


class ToolAgent(BaseAgent):
    """Clase base para agentes de cálculo físico determinista local."""

    domain = "tools"
    preferred_model = "local_tools"
    fallback_models: list[str] = []
    project = ""

    @property
    def system_prompt(self) -> str:
        return (
            f"Herramientas físicas deterministas del proyecto {self.project}. "
            "No usa LLM; si falta una herramienta o un dato, se indica sin inventar."
        )

    async def run(self, task: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        _ = context
        try:
            eng = get_engine()
            res = await asyncio.to_thread(eng.run_tool, self.project, task)
        except Exception as exc:
            return {
                "agent": self.name,
                "domain": self.domain,
                "model_used": self.preferred_model,
                "tool": None,
                "output": f"[{self.project}] error ejecutando herramienta local: {exc}",
                "status": "error",
                "evidencia": "E0_sin_calculo",
                "es_evidencia": False,
            }

        tool_name = res.get("tool") if isinstance(res, dict) else None
        if tool_name is None:
            avail = res.get("available_tools", []) if isinstance(res, dict) else []
            avail_txt = ", ".join(str(t) for t in avail) if avail else "ninguna"
            return {
                "agent": self.name,
                "domain": self.domain,
                "model_used": self.preferred_model,
                "tool": None,
                "output": f"[{self.project}] ninguna herramienta encaja. Disponibles: {avail_txt}",
                "status": "no_tool",
                "evidencia": "E0_sin_calculo",
                "es_evidencia": False,
            }

        tool_output = res.get("output", "")
        return {
            "agent": self.name,
            "domain": self.domain,
            "model_used": self.preferred_model,
            "tool": tool_name,
            "output": f"[{tool_name}]\n{tool_output}",
            "status": "ok",
            "evidencia": "E1_calculo_local",
            "es_evidencia": True,
        }


def _make(pid: str) -> type[ToolAgent]:
    cls = type(
        f"Tool_{pid}",
        (ToolAgent,),
        {
            "name": f"tool_{pid}",
            "project": pid,
            "description": _DESCR[pid],
            "__module__": __name__,
        },
    )
    return register(cls)


for _pid in _DESCR:
    _make(_pid)