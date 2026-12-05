"""Persistence of the faena_alias table: known aliases and the manual review queue."""

import sqlalchemy as sa

from ingestion.resolution import Decision, FaenaRef, normalize_name


def load_faenas(conn: sa.Connection) -> list[FaenaRef]:
    rows = conn.execute(sa.text("SELECT id, name, NULL, region FROM faena"))
    return [FaenaRef(r[0], r[1], r[2], r[3]) for r in rows]


def load_aliases(conn: sa.Connection) -> dict[str, int]:
    """Aliases that are safe to use as exact matches (auto or confirmed by a human)."""
    rows = conn.execute(sa.text("SELECT alias, faena_id FROM faena_alias WHERE status IN ('auto', 'confirmed')"))
    return {r[0]: r[1] for r in rows}


def record_decision(conn: sa.Connection, name: str, source: str, decision: Decision) -> None:
    """Store the outcome: auto links become aliases; doubtful ones wait in the review queue."""
    if decision.faena_id is None or decision.status == "new":
        return
    conn.execute(
        sa.text(
            """
            INSERT INTO faena_alias (faena_id, alias, source, confidence, status)
            VALUES (:faena, :alias, :source, :confidence, :status)
            ON CONFLICT (alias, source) DO NOTHING
            """
        ),
        {
            "faena": decision.faena_id,
            "alias": normalize_name(name),
            "source": source,
            "confidence": round(decision.score, 2),
            "status": decision.status,
        },
    )
