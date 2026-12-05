"""Build the project panel: one self-contained HTML page with all the accumulated data.

Inputs (not all versioned): the SNIFA open-data CSVs in data/bronze/snifa/, the kanban, and the local API
(the Minera Centinela case). Output: docs/panel/data.json, docs/panel/index.html (standalone) and
docs/panel/artifact.html (fragment for the Artifact tool).

Usage: python tools/analysis/build_panel.py [--api http://127.0.0.1:8000]
"""

import argparse
import csv
import json
import re
import subprocess
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRONZE = ROOT / "data" / "bronze" / "snifa"
OUT = ROOT / "docs" / "panel"
TEMPLATE = Path(__file__).with_name("panel_template.html")


def rows(name: str) -> list[dict[str, str]]:
    with open(BRONZE / name, encoding="latin-1", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=";"))


def key(value: str) -> str:
    return str(int(float(value))) if value.strip() else ""


def number(value: str) -> float:
    try:
        return float(value.replace(",", "."))
    except ValueError:
        return 0.0


def iso(value: str) -> str:
    """'30-07-2020 ...' -> '2020-07-30' (empty stays empty)."""
    match = re.match(r"(\d{2})-(\d{2})-(\d{4})", value.strip())
    return f"{match.group(3)}-{match.group(2)}-{match.group(1)}" if match else ""


def snifa_units() -> dict[str, object]:
    uf, fisc, sanc = rows("uf_instrumentos.csv"), rows("fiscalizaciones.csv"), rows("sancionatorios.csv")
    all_units: dict[str, dict[str, str]] = {}
    for r in uf:
        all_units.setdefault(key(r["UnidadFiscalizableId"]), r)
    mines = {
        i: u
        for i, u in all_units.items()
        if "Antofagasta" in u["RegionNombre"] and u["CategoriaEconomicaNombre"].startswith("Miner")
    }
    rcas = Counter(key(r["UnidadFiscalizableId"]) for r in uf if r["SiglaInstrumento"] == "RCA")
    inspections: dict[str, list[int]] = {}
    for r in fisc:
        unit = key(r["UnidadFiscalizableId"])
        if unit in mines and r["Ano"].strip():
            inspections.setdefault(unit, []).append(int(float(r["Ano"])))
    proceedings = []
    for r in sanc:
        unit = key(r["UnidadFiscalizableId"])
        if unit in mines:
            proceedings.append(
                {
                    "unit_id": unit,
                    "unit": mines[unit]["Nombre"],
                    "expediente": r["Expediente"],
                    "type": r["ProcesoSancionTipoNombre"],
                    "status": r["ProcesoSancionEstado"],
                    "start": iso(r["FechaInicio"]),
                    "end": iso(r["FechaTermino"]),
                    "fine_uta": number(r["MultaTotalUTA"]),
                    "url": f"https://snifa.sma.gob.cl/Sancionatorio/Ficha/{key(r['ProcesoSancionId'])}",
                }
            )
    fines: Counter[str] = Counter()
    count: Counter[str] = Counter()
    for p in proceedings:
        fines[str(p["unit_id"])] += float(p["fine_uta"])  # type: ignore[arg-type]
        count[str(p["unit_id"])] += 1
    units = []
    for unit, u in mines.items():
        years = inspections.get(unit, [])
        try:
            lat, lon = float(u["Latitud"]), float(u["Longitud"])
        except ValueError:
            lat = lon = 0.0
        units.append(
            {
                "id": unit,
                "name": u["Nombre"],
                "comuna": u["ComunaNombre"],
                "kind": u["SubCategoriaEconomicaNombre"],
                "lat": lat,
                "lon": lon,
                "rca": rcas[unit],
                "fisc": len(years),
                "last_fisc": max(years) if years else None,
                "sanc": count[unit],
                "fine_uta": fines[unit],
                "url": f"https://snifa.sma.gob.cl/UnidadFiscalizable/Ficha/{unit}",
            }
        )
    by_year = Counter(y for ys in inspections.values() for y in ys)
    return {
        "chile_units": len(all_units),
        "units": sorted(units, key=lambda x: -(int(x["rca"]) + int(x["fisc"]))),  # type: ignore[call-overload]
        "proceedings": sorted(proceedings, key=lambda p: str(p["start"]), reverse=True),
        "fisc_by_year": sorted((y, n) for y, n in by_year.items() if y >= 2010),
    }


def fetch(api: str, path: str) -> object:
    with urllib.request.urlopen(f"{api}{path}", timeout=20) as response:  # noqa: S310 (local API)
        return json.load(response)


def project_facts() -> dict[str, object]:
    board = json.loads((ROOT / "kanban" / "kanban.json").read_text(encoding="utf-8"))
    commits = subprocess.run(
        ["git", "rev-list", "--count", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False
    )
    tests = subprocess.run(
        ["python", "-m", "pytest", "--co", "-q"], cwd=ROOT, capture_output=True, text=True, check=False
    )
    match = re.search(r"(\d+) tests? collected", tests.stdout)
    return {
        "cards": Counter(c["columna"] for c in board["tarjetas"]),
        "cards_total": len(board["tarjetas"]),
        "commits": int(commits.stdout.strip() or 0),
        "tests": int(match.group(1)) if match else None,
        "adr": len(list((ROOT / "docs" / "adr").glob("00[0-9][0-9]-*.md"))) - 1,
        "built": date.today().isoformat(),
    }


def main(api: str) -> None:
    data = snifa_units()
    faena_id = 1
    data["centinela"] = {
        "ficha": fetch(api, f"/faenas/{faena_id}"),
        "timeline": fetch(api, f"/faenas/{faena_id}/timeline"),
    }
    data["project"] = project_facts()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    fragment = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", payload)
    (OUT / "artifact.html").write_text(fragment, encoding="utf-8")
    standalone = '<!doctype html>\n<html lang="es"><head><meta charset="utf-8">\n'
    standalone += '<meta name="viewport" content="width=device-width, initial-scale=1">\n</head><body>\n' + fragment
    (OUT / "index.html").write_text(standalone + "\n</body></html>\n", encoding="utf-8")
    print(f"units={len(data['units'])} proceedings={len(data['proceedings'])} -> {OUT}")  # type: ignore[arg-type]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--api", default="http://127.0.0.1:8000")
    main(parser.parse_args().api)
