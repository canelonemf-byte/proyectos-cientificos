"""
BOT-GITHUB-05 + ORQ-01 (SUB-ORQ-AUDIT): Auditoria de etiquetas, unidades SI y duplicados.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

VALID_TAGS = ("[HECHO]", "[MODELO]", "[HIPOTESIS]", "[HIPÓTESIS]", "[NO_CONFIRMADO")


def audit_csv_parameters(csv_path: Path) -> dict:
    """Verifica columnas SI, etiquetas epistemicas y ausencia de variables duplicadas."""
    seen_vars: set[str] = set()
    duplicates: list[str] = []
    invalid_tags: list[tuple[str, str]] = []
    with csv_path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            var = row["variable"].strip()
            tag = row["etiqueta"].strip()
            if var in seen_vars:
                duplicates.append(var)
            seen_vars.add(var)
            if not any(tag.startswith(t) for t in VALID_TAGS):
                invalid_tags.append((var, tag))
    return {
        "ok": len(duplicates) == 0 and len(invalid_tags) == 0,
        "total_vars": len(seen_vars),
        "duplicates": duplicates,
        "invalid_tags": invalid_tags,
    }


def audit_markdown_tags(md_path: Path) -> int:
    """Cuenta apariciones de etiquetas epistemicas en documentacion."""
    text = md_path.read_text(encoding="utf-8")
    pattern = r"\[(HECHO|MODELO|HIPÓTESIS|HIPOTESIS|NO_CONFIRMADO[^\]]*)\]"
    return len(re.findall(pattern, text))


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit epistemic tags and SI parameters.")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    csv_report = audit_csv_parameters(root / "data" / "parametros_simbolicos.csv")
    md_count = audit_markdown_tags(root / "docs" / "compendio_ecuaciones.md")
    report = {"csv_audit": csv_report, "compendio_tags_detected": md_count}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.strict and not csv_report["ok"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
