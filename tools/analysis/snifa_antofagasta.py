"""Quick size check of the public SNIFA open data for mining units in the Antofagasta region.

Usage: python tools/analysis/snifa_antofagasta.py <uf_instrumentos.csv> <fiscalizaciones.csv> <sancionatorios.csv>
The CSV files come from the SNIFA open data page (Google Drive folders) and are not versioned.
"""

import csv
import sys
from collections import Counter


def rows(path: str) -> list[dict[str, str]]:
    with open(path, encoding="latin-1", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=";"))


def key(value: str) -> str:
    return str(int(float(value))) if value.strip() else ""


def main(uf_path: str, fisc_path: str, sanc_path: str) -> None:
    uf, fisc, sanc = rows(uf_path), rows(fisc_path), rows(sanc_path)
    units = {}
    for r in uf:
        units.setdefault(key(r["UnidadFiscalizableId"]), r)
    mines = {
        i: u
        for i, u in units.items()
        if "Antofagasta" in u["RegionNombre"] and u["CategoriaEconomicaNombre"].startswith("Miner")
    }
    inspections = Counter(key(r["UnidadFiscalizableId"]) for r in fisc if key(r["UnidadFiscalizableId"]) in mines)
    proceedings = [r for r in sanc if key(r["UnidadFiscalizableId"]) in mines]
    rcas = Counter(
        key(r["UnidadFiscalizableId"])
        for r in uf
        if key(r["UnidadFiscalizableId"]) in mines and r["SiglaInstrumento"] == "RCA"
    )
    rich = [i for i in mines if rcas[i] >= 5 and inspections[i] >= 3]
    print(f"Units in Chile: {len(units)} | mining units in Antofagasta: {len(mines)}")
    print(f"With RCA: {sum(1 for i in mines if rcas[i])} ({sum(rcas.values())} RCA)")
    print(f"With inspections: {len(inspections)} ({sum(inspections.values())})")
    print(f"Sanction proceedings: {len(proceedings)}")
    print(f"'Rich' units (>=5 RCA and >=3 inspections): {len(rich)}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
