"""Load the Minera Centinela fixtures into the database (demo data for the API and the web app).

Usage: DATABASE_URL=postgresql+psycopg://... python -m ingestion.snifa.load_fixtures
"""

import os
from datetime import UTC, datetime
from pathlib import Path

import sqlalchemy as sa

from ingestion.snifa.gold import SourcePage, UnitBundle, load_unit
from ingestion.snifa.parser import (
    parse_infringed_rcas,
    parse_instruments,
    parse_sanction_case,
    parse_unit_header,
    parse_unit_links,
)
from ingestion.snifa.silver import to_silver_rcas

FIXTURES = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "snifa"
UNIT_URL = "https://snifa.sma.gob.cl/UnidadFiscalizable/Ficha/11667"


def read(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def build_bundle() -> UnitBundle:
    unit_page = read("unidad_fiscalizable_11667_cabecera_enlaces.html")
    rcas, _quarantine = to_silver_rcas(parse_instruments(read("unidad_fiscalizable_11667_instrumentos.html")))
    sanction_page = read("sancionatorio_ficha_3134.html")
    case = {**parse_sanction_case(sanction_page), "infringed_rcas": parse_infringed_rcas(sanction_page)}
    links = parse_unit_links(unit_page)
    return UnitBundle(
        unit_id="11667",
        header=parse_unit_header(unit_page),
        page=SourcePage(url=UNIT_URL, content=unit_page.encode(), captured_at=datetime(2026, 12, 5, tzinfo=UTC)),
        rcas=rcas,
        inspections=[{"expediente": i["expediente"], "year": i["year"]} for i in links["inspections"]],
        proceedings=[case],
    )


if __name__ == "__main__":
    engine = sa.create_engine(os.environ["DATABASE_URL"])
    with engine.begin() as conn:
        faena_id = load_unit(conn, build_bundle())
    print(f"Loaded faena id={faena_id}")
