"""Gold model: faena, holders, SEIA projects, RCA, inspections, sanctions.

Revision ID: 0001
Revises:
"""
from alembic import op

revision = "0001"
down_revision = None

TABLES = [
    "sanction",
    "charge",
    "sanction_proceeding",
    "inspection",
    "faena_seia_project",
    "rca",
    "seia_project",
    "faena_alias",
    "faena",
    "holder",
    "source_document",
]

SCHEMA = """
CREATE TABLE source_document (
    id           bigserial PRIMARY KEY,
    source       text        NOT NULL,
    url          text        NOT NULL,
    captured_at  timestamptz NOT NULL,
    sha256       char(64)    NOT NULL,
    bronze_key   text,
    UNIQUE (url, sha256)
);
CREATE TABLE holder (
    id    bigserial PRIMARY KEY,
    name  text NOT NULL,
    rut   text UNIQUE
);
CREATE TABLE faena (
    id                  bigserial PRIMARY KEY,
    name                text NOT NULL,
    region              text NOT NULL,
    commodity           text,
    holder_id           bigint REFERENCES holder (id),
    snifa_unit_id       text UNIQUE,
    geom                geometry(Point, 4326),
    source_document_id  bigint NOT NULL REFERENCES source_document (id)
);
CREATE TABLE faena_alias (
    id          bigserial PRIMARY KEY,
    faena_id    bigint NOT NULL REFERENCES faena (id),
    alias       text   NOT NULL,
    source      text   NOT NULL,
    confidence  numeric(3, 2) NOT NULL CHECK (confidence BETWEEN 0 AND 1),
    status      text   NOT NULL DEFAULT 'pending_review'
                CHECK (status IN ('auto', 'pending_review', 'confirmed', 'rejected')),
    UNIQUE (alias, source)
);
CREATE TABLE seia_project (
    id                  bigserial PRIMARY KEY,
    seia_expediente_id  text NOT NULL UNIQUE,
    name                text NOT NULL,
    entry_route         text CHECK (entry_route IN ('DIA', 'EIA')),
    source_document_id  bigint NOT NULL REFERENCES source_document (id)
);
CREATE TABLE rca (
    id                  bigserial PRIMARY KEY,
    seia_project_id     bigint NOT NULL REFERENCES seia_project (id),
    number              text NOT NULL,
    year                integer NOT NULL,
    source_document_id  bigint NOT NULL REFERENCES source_document (id),
    UNIQUE (number, year)
);
CREATE TABLE faena_seia_project (
    faena_id         bigint NOT NULL REFERENCES faena (id),
    seia_project_id  bigint NOT NULL REFERENCES seia_project (id),
    PRIMARY KEY (faena_id, seia_project_id)
);
CREATE TABLE inspection (
    id                  bigserial PRIMARY KEY,
    faena_id            bigint NOT NULL REFERENCES faena (id),
    expediente          text NOT NULL UNIQUE,
    year                integer,
    kind                text,
    source_document_id  bigint NOT NULL REFERENCES source_document (id)
);
CREATE TABLE sanction_proceeding (
    id                  bigserial PRIMARY KEY,
    faena_id            bigint NOT NULL REFERENCES faena (id),
    expediente          text NOT NULL UNIQUE,
    started_on          date,
    ended_on            date,
    status              text,
    fine_utas           numeric(10, 2),
    paid                boolean,
    source_document_id  bigint NOT NULL REFERENCES source_document (id)
);
CREATE TABLE charge (
    id                bigserial PRIMARY KEY,
    proceeding_id     bigint NOT NULL REFERENCES sanction_proceeding (id),
    description       text NOT NULL,
    severity          text,
    infringed_rca_id  bigint REFERENCES rca (id)
);
CREATE TABLE sanction (
    id             bigserial PRIMARY KEY,
    proceeding_id  bigint NOT NULL REFERENCES sanction_proceeding (id),
    kind           text NOT NULL,
    fine_utas      numeric(10, 2)
);
"""


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")
    for statement in SCHEMA.split(";\n"):
        if statement.strip():
            op.execute(statement)


def downgrade() -> None:
    for table in TABLES:
        op.execute(f"DROP TABLE IF EXISTS {table} CASCADE")
