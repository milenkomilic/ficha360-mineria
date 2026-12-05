"""Embed the Mermaid sources (docs/arquitectura/diagramas/*.mmd) into the Markdown docs.

The .mmd files are the single source of truth. Markdown files reference them with markers:

    <!-- diagrama:01-fisico-local.mmd -->
    ```mermaid
    ...generated...
    ```
    <!-- /diagrama -->

Usage:
    python tools/diagramas/sync.py           # rewrite the blocks
    python tools/diagramas/sync.py --check   # exit 1 if any Markdown is out of date
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "docs" / "arquitectura"
SOURCES_DIR = DOCS_DIR / "diagramas"
BLOCK = re.compile(r"(<!-- diagrama:(?P<name>[\w.-]+\.mmd) -->\n)(?P<body>.*?)(<!-- /diagrama -->)", re.S)


def render(md: str, md_path: Path) -> str:
    def replace(match: re.Match[str]) -> str:
        source = SOURCES_DIR / match["name"]
        if not source.exists():
            raise SystemExit(f"{md_path.name}: no existe {source.relative_to(ROOT)}")
        code = source.read_text(encoding="utf-8").strip("\n")
        return f"{match.group(1)}```mermaid\n{code}\n```\n{match.group(4)}"

    return BLOCK.sub(replace, md)


def main(argv: list[str]) -> int:
    check = "--check" in argv
    stale: list[str] = []
    for md_path in sorted(DOCS_DIR.glob("*.md")):
        current = md_path.read_text(encoding="utf-8")
        updated = render(current, md_path)
        if updated != current:
            stale.append(md_path.name)
            if not check:
                md_path.write_text(updated, encoding="utf-8", newline="\n")
    if check and stale:
        print("Desactualizados (ejecuta python tools/diagramas/sync.py): " + ", ".join(stale))
        return 1
    print("Actualizados: " + ", ".join(stale) if stale else "Diagramas sincronizados.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
