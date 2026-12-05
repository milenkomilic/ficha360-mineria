"""Migration tests against a real PostgreSQL+PostGIS+pgvector container (needs Docker)."""

import os
import subprocess
import sys
from collections.abc import Iterator

import pytest
import sqlalchemy as sa
from testcontainers.postgres import PostgresContainer

IMAGE = "ficha360/database:local"


@pytest.fixture(scope="module")
def url() -> Iterator[str]:
    with PostgresContainer(IMAGE, username="t", password="t", dbname="t", driver="psycopg") as pg:
        yield pg.get_connection_url()


def alembic(url: str, *args: str) -> None:
    env = {**os.environ, "DATABASE_URL": url}
    subprocess.run([sys.executable, "-m", "alembic", *args], check=True, env=env)


def tables(url: str) -> set[str]:
    with sa.create_engine(url).connect() as conn:
        rows = conn.execute(sa.text("select tablename from pg_tables where schemaname='public'"))
        return {r[0] for r in rows}


def test_upgrade_creates_gold_tables(url: str) -> None:
    alembic(url, "upgrade", "head")
    expected = {"faena", "faena_alias", "rca", "sanction_proceeding", "charge", "source_document"}
    assert expected <= tables(url)


def test_provenance_is_mandatory(url: str) -> None:
    with sa.create_engine(url).begin() as conn, pytest.raises(sa.exc.IntegrityError):
        conn.execute(sa.text("insert into faena (name, region) values ('x', 'y')"))


def test_alias_confidence_is_bounded(url: str) -> None:
    insert_doc = "insert into source_document (source,url,captured_at,sha256) values ('t','u',now(),repeat('a',64))"
    with sa.create_engine(url).begin() as conn:
        conn.execute(sa.text(insert_doc))
        conn.execute(sa.text("insert into faena (name,region,source_document_id) values ('f','r',1)"))
    with sa.create_engine(url).begin() as conn, pytest.raises(sa.exc.IntegrityError):
        conn.execute(sa.text("insert into faena_alias (faena_id,alias,source,confidence) values (1,'a','s',1.5)"))


def test_downgrade_is_reversible(url: str) -> None:
    alembic(url, "downgrade", "base")
    assert "faena" not in tables(url)
    alembic(url, "upgrade", "head")
    assert "faena" in tables(url)
