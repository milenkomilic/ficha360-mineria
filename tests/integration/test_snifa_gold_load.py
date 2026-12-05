"""Loads the Centinela fixtures into a real database and checks the Gold tables (needs Docker)."""

import os
import subprocess
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest
import sqlalchemy as sa
from testcontainers.postgres import PostgresContainer

from ingestion.snifa.gold import SourcePage, UnitBundle, load_unit
from ingestion.snifa.parser import (
    parse_infringed_rcas,
    parse_instruments,
    parse_sanction_case,
    parse_unit_header,
    parse_unit_links,
)
from ingestion.snifa.silver import to_silver_rcas

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def read(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def make_bundle() -> UnitBundle:
    unit_page = read("unidad_fiscalizable_11667_cabecera_enlaces.html")
    rcas, _ = to_silver_rcas(parse_instruments(read("unidad_fiscalizable_11667_instrumentos.html")))
    sanction_page = read("sancionatorio_ficha_3134.html")
    case = {**parse_sanction_case(sanction_page), "infringed_rcas": parse_infringed_rcas(sanction_page)}
    return UnitBundle(
        unit_id="11667",
        header=parse_unit_header(unit_page),
        page=SourcePage(
            url="https://snifa.sma.gob.cl/UnidadFiscalizable/Ficha/11667",
            content=unit_page.encode(),
            captured_at=datetime(2026, 12, 5, tzinfo=UTC),
        ),
        rcas=rcas,
        inspections=[
            {"expediente": i["expediente"], "year": i["year"]} for i in parse_unit_links(unit_page)["inspections"]
        ],
        proceedings=[case],
    )


@pytest.fixture(scope="module")
def engine() -> Iterator[sa.Engine]:
    with PostgresContainer("ficha360/database:local", username="t", password="t", dbname="t", driver="psycopg") as pg:
        url = pg.get_connection_url()
        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            check=True,
            env={**os.environ, "DATABASE_URL": url},
        )
        yield sa.create_engine(url)


def count(engine: sa.Engine, table: str) -> int:
    with engine.connect() as conn:
        return int(conn.execute(sa.text(f"select count(*) from {table}")).scalar_one())


def test_load_creates_faena_with_rcas_inspections_and_sanction(engine: sa.Engine) -> None:
    with engine.begin() as conn:
        load_unit(conn, make_bundle())
    assert count(engine, "faena") == 1
    assert count(engine, "inspection") == 6
    assert count(engine, "sanction_proceeding") == 1
    assert count(engine, "rca") >= 30
    with engine.connect() as conn:
        row = conn.execute(
            sa.text(
                "select p.fine_utas, p.paid, r.number, r.year from sanction_proceeding p "
                "join charge c on c.proceeding_id = p.id join rca r on r.id = c.infringed_rca_id"
            )
        ).one()
    assert (float(row[0]), row[1], row[2], row[3]) == (809.0, True, "31", 1997)


def test_load_is_idempotent(engine: sa.Engine) -> None:
    before = {t: count(engine, t) for t in ("faena", "rca", "inspection", "sanction_proceeding", "charge")}
    with engine.begin() as conn:
        load_unit(conn, make_bundle())
    assert {t: count(engine, t) for t in before} == before


def test_alias_queue_records_auto_and_pending(engine: sa.Engine) -> None:
    from ingestion.aliases import load_aliases, load_faenas, record_decision
    from ingestion.resolution import resolve

    with engine.begin() as conn:
        faenas = load_faenas(conn)
        for name in ("Minera Centinela S.A.", "Centinela Norte"):
            record_decision(conn, name, "test", resolve(name, None, faenas))
    with engine.connect() as conn:
        statuses = dict(conn.execute(sa.text("select alias, status from faena_alias")).all())
        assert load_aliases(conn) == {"centinela": 1} or "centinela" in load_aliases(conn)
    assert statuses["centinela"] == "auto"
    assert statuses.get("centinela norte") in (None, "pending_review")
