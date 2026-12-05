"""Ejecuta todas las verificaciones del proyecto y muestra un resumen.

Uso: python tools/verificar.py

No mueve tarjetas, no hace commit ni push. Esas acciones las decide el usuario.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHECKS = [
    ("Kanban (validador)", [sys.executable, "kanban/validate.py"]),
    ("Diagramas (sync --check)", [sys.executable, "tools/diagramas/sync.py", "--check"]),
    ("Pruebas (pytest)", [sys.executable, "-m", "pytest", "-q"]),
    ("Estilo (ruff)", [sys.executable, "-m", "ruff", "check", "."]),
]


def main() -> int:
    resultados: list[tuple[str, bool]] = []
    for nombre, cmd in CHECKS:
        print(f"\n=== {nombre}")
        proc = subprocess.run(cmd, cwd=ROOT)
        resultados.append((nombre, proc.returncode == 0))

    print("\n=== Resumen")
    for nombre, ok in resultados:
        print(f"  {'OK   ' if ok else 'FALLA'} {nombre}")
    return 0 if all(ok for _, ok in resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
