"""Link RCAs of a unidad fiscalizable with its sanction proceeding (T-010).

Usage: python -m ingestion.snifa.link_unit <unit_page.html> <sanction_page.html>
"""

import sys
from pathlib import Path
from typing import Any

from ingestion.snifa.parser import parse_infringed_rcas, parse_instruments, parse_sanction_case

SEIA_URL = "http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente={}"


def link(unit_html: str, sanction_html: str) -> list[dict[str, Any]]:
    case = parse_sanction_case(sanction_html)
    infringed = {ref.split("/")[0].lstrip("0") + "/" + ref.split("/")[1] for ref in parse_infringed_rcas(sanction_html)}
    rows = []
    for rca in parse_instruments(unit_html):
        key = f"{rca['rca_numero'].lstrip('0')}/{rca['rca_anio']}"
        rows.append({**rca, "rca": key, "sancionatorio": case["expediente"] if key in infringed else None})
    return rows


def to_markdown(rows: list[dict[str, Any]]) -> str:
    out = ["| RCA | Año | Proyecto | Titular | Expediente SEIA | Sancionatorio |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["rca_anio"]):
        seia = SEIA_URL.format(r["seia_expediente_id"]) if r["seia_expediente_id"] else "(sin enlace)"
        out.append(
            f"| {r['rca']} | {r['rca_anio']} | {r['nombre']} | {r['titular']} | {seia} | {r['sancionatorio'] or ''} |"
        )
    return "\n".join(out)


if __name__ == "__main__":
    unit, sanction = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:3])
    print(to_markdown(link(unit, sanction)))
