"""Load validated SNIFA data of one unidad fiscalizable into the Gold tables. Idempotent (upserts)."""

import hashlib
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

import sqlalchemy as sa

from ingestion.snifa.silver import RcaRecord


@dataclass
class SourcePage:
    url: str
    content: bytes
    captured_at: datetime
    bronze_key: str | None = None


@dataclass
class UnitBundle:
    unit_id: str
    header: dict[str, Any]
    page: SourcePage
    rcas: list[RcaRecord]
    inspections: list[dict[str, Any]]
    proceedings: list[dict[str, Any]] = field(
        default_factory=list
    )  # parse_sanction_case + "infringed_rcas" + "snifa_id"


def register_document(conn: sa.Connection, page: SourcePage) -> int:
    digest = hashlib.sha256(page.content).hexdigest()
    row = conn.execute(
        sa.text(
            """
            INSERT INTO source_document (source, url, captured_at, sha256, bronze_key)
            VALUES ('snifa', :url, :at, :sha, :key)
            ON CONFLICT (url, sha256) DO UPDATE SET bronze_key = EXCLUDED.bronze_key
            RETURNING id
            """
        ),
        {"url": page.url, "at": page.captured_at, "sha": digest, "key": page.bronze_key},
    ).one()
    return int(row[0])


def _scalar(conn: sa.Connection, sql: str, params: dict[str, Any]) -> int:
    return int(conn.execute(sa.text(sql), params).scalar_one())


def load_unit(conn: sa.Connection, bundle: UnitBundle) -> int:
    """Insert or update the faena, its RCAs, inspections and sanction proceedings. Returns the faena id."""
    doc = register_document(conn, bundle.page)
    faena_id = _scalar(
        conn,
        """
        INSERT INTO faena (name, region, commodity, snifa_unit_id, source_document_id)
        VALUES (:name, :region, :commodity, :unit, :doc)
        ON CONFLICT (snifa_unit_id) DO UPDATE SET name = EXCLUDED.name, region = EXCLUDED.region
        RETURNING id
        """,
        {
            "name": bundle.header["name"],
            "region": bundle.header["region"],
            "commodity": bundle.header["category"],
            "unit": bundle.unit_id,
            "doc": doc,
        },
    )
    rca_ids: dict[str, int] = {}
    for rca in bundle.rcas:
        if rca.seia_expediente_id is None:
            continue
        project_id = _scalar(
            conn,
            """
            INSERT INTO seia_project (seia_expediente_id, name, source_document_id)
            VALUES (:exp, :name, :doc)
            ON CONFLICT (seia_expediente_id) DO UPDATE SET name = EXCLUDED.name
            RETURNING id
            """,
            {"exp": rca.seia_expediente_id, "name": rca.nombre, "doc": doc},
        )
        rca_ids[rca.rca_key] = _scalar(
            conn,
            """
            INSERT INTO rca (seia_project_id, number, year, source_document_id)
            VALUES (:project, :number, :year, :doc)
            ON CONFLICT (number, year) DO UPDATE SET seia_project_id = EXCLUDED.seia_project_id
            RETURNING id
            """,
            {"project": project_id, "number": str(int(rca.rca_numero)), "year": rca.rca_anio, "doc": doc},
        )
        conn.execute(
            sa.text(
                "INSERT INTO faena_seia_project (faena_id, seia_project_id) VALUES (:f, :p) ON CONFLICT DO NOTHING"
            ),
            {"f": faena_id, "p": project_id},
        )
    for inspection in bundle.inspections:
        conn.execute(
            sa.text(
                """
                INSERT INTO inspection (faena_id, expediente, year, kind, source_document_id)
                VALUES (:f, :exp, :year, :kind, :doc)
                ON CONFLICT (expediente) DO UPDATE SET year = EXCLUDED.year, kind = EXCLUDED.kind
                """
            ),
            {
                "f": faena_id,
                "exp": inspection["expediente"],
                "year": inspection.get("year"),
                "kind": inspection.get("kind"),
                "doc": doc,
            },
        )
    for case in bundle.proceedings:
        proceeding_id = _scalar(
            conn,
            """
            INSERT INTO sanction_proceeding (faena_id, expediente, started_on, ended_on, status, fine_utas, paid, source_document_id)
            VALUES (:f, :exp, :start, :end, :status, :fine, :paid, :doc)
            ON CONFLICT (expediente) DO UPDATE SET ended_on = EXCLUDED.ended_on, status = EXCLUDED.status,
                fine_utas = EXCLUDED.fine_utas, paid = EXCLUDED.paid
            RETURNING id
            """,
            {
                "f": faena_id,
                "exp": case["expediente"],
                "start": case["fecha_inicio"],
                "end": case["fecha_termino"],
                "status": case["estado"],
                "fine": _fine_utas(case["multa"]),
                "paid": case["estado_pago"] == "Pagada",
                "doc": doc,
            },
        )
        conn.execute(sa.text("DELETE FROM charge WHERE proceeding_id = :p"), {"p": proceeding_id})
        for ref in case.get("infringed_rcas", []):
            number, year = ref.split("/")
            conn.execute(
                sa.text("INSERT INTO charge (proceeding_id, description, infringed_rca_id) VALUES (:p, :d, :rca)"),
                {"p": proceeding_id, "d": f"Infringed RCA {ref}", "rca": rca_ids.get(f"{int(number)}/{year}")},
            )
    return faena_id


def _fine_utas(raw: str) -> float | None:
    """'809 U.T.A.' -> 809.0; anything else -> None."""
    digits = raw.split()[0].replace(".", "").replace(",", ".") if raw else ""
    try:
        return float(digits)
    except ValueError:
        return None
