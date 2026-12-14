"""
Escáner automático de licencias, derechos de autor, atribuciones de terceros y secretos
para repositorios AGs-Core v3.6.1 y MEI-RIT antes de `git push`.
Autoría: Lázaro López Paz (El Prat de Llobregat, Barcelona, España) e Inteligencia Artificial.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ALLOWED_EXTENSIONS = {".py", ".md", ".yml", ".yaml", ".sh", ".csv"}
IGNORE_DIRS = {".git", "__pycache__", ".venv", "venv", ".pytest_cache"}

THIRD_PARTY_COPYRIGHT_RE = re.compile(
    r"copyright\s*\(c\)\s*\d{4}[^\n]*", re.IGNORECASE
)
SECRET_PATTERNS = [
    ("openai_key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("aws_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private_key", re.compile(r"-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----")),
]


def scan_repository(root: Path) -> dict:
    files_scanned = 0
    third_party_notices = []
    secret_hits = []
    missing_license = not (root / "LICENSE").exists()

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        files_scanned += 1
        rel = str(path.relative_to(root))
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for match in THIRD_PARTY_COPYRIGHT_RE.finditer(text):
            line = match.group(0).strip()
            if "Lázaro López Paz" not in line and "Lazaro Lopez Paz" not in line:
                third_party_notices.append({"file": rel, "notice": line})

        for label, pat in SECRET_PATTERNS:
            if pat.search(text):
                secret_hits.append({"file": rel, "type": label})

    unexpected_notices = [n for n in third_party_notices if not Path(n["file"]).name.upper().startswith("NOTICE")]
    ok = (not missing_license) and (len(unexpected_notices) == 0) and (len(secret_hits) == 0)
    return {
        "ok": ok,
        "files_scanned": files_scanned,
        "missing_license": missing_license,
        "third_party_notices": third_party_notices,
        "secret_hits": secret_hits,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Auditar licencias y secretos del repositorio.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--strict", action="store_true", help="Salir con código 1 si se detecta algún problema.")
    args = parser.parse_args()

    report = scan_repository(args.root)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.strict and not report["ok"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
