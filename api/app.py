"""Ficha 360 API: faena search, ficha and timeline. Every item carries its source (traceability, RNF-01)."""

import os
from functools import lru_cache
from typing import Any

import sqlalchemy as sa
from fastapi import Depends, FastAPI, HTTPException, Query

app = FastAPI(title="Ficha 360° de Cumplimiento por Faena", version="0.1.0")


@lru_cache
def get_engine() -> sa.Engine:
    return sa.create_engine(os.environ["DATABASE_URL"])


def _source(row: Any) -> dict[str, Any]:
    return {"url": row.url, "captured_at": row.captured_at.isoformat(), "sha256": row.sha256}


@app.get("/faenas")
def search_faenas(
    q: str = Query(min_length=2, max_length=80), engine: sa.Engine = Depends(get_engine)
) -> list[dict[str, Any]]:
    with engine.connect() as conn:
        rows = conn.execute(
            sa.text(
                "SELECT id, name, region, snifa_unit_id FROM faena WHERE name ILIKE :pattern ORDER BY name LIMIT 25"
            ),
            {"pattern": f"%{q}%"},
        )
        return [dict(r._mapping) for r in rows]


def _faena(conn: sa.Connection, faena_id: int) -> dict[str, Any]:
    row = conn.execute(
        sa.text("SELECT id, name, region, commodity, snifa_unit_id FROM faena WHERE id = :id"), {"id": faena_id}
    ).first()
    if row is None:
        raise HTTPException(status_code=404, detail="Faena not found")
    return dict(row._mapping)


_RCAS = """
SELECT r.number, r.year, p.name, p.seia_expediente_id, d.url, d.captured_at, d.sha256
FROM rca r JOIN seia_project p ON p.id = r.seia_project_id
JOIN faena_seia_project fp ON fp.seia_project_id = p.id
JOIN source_document d ON d.id = r.source_document_id
WHERE fp.faena_id = :id ORDER BY r.year, r.number
"""
_INSPECTIONS = """
SELECT i.expediente, i.year, i.kind, d.url, d.captured_at, d.sha256
FROM inspection i JOIN source_document d ON d.id = i.source_document_id
WHERE i.faena_id = :id ORDER BY i.year, i.expediente
"""
_PROCEEDINGS = """
SELECT sp.id, sp.expediente, sp.started_on, sp.ended_on, sp.status, sp.fine_utas, sp.paid,
       d.url, d.captured_at, d.sha256
FROM sanction_proceeding sp JOIN source_document d ON d.id = sp.source_document_id
WHERE sp.faena_id = :id ORDER BY sp.started_on
"""
_INFRINGED = """
SELECT r.number || '/' || r.year FROM charge c JOIN rca r ON r.id = c.infringed_rca_id
WHERE c.proceeding_id = :id ORDER BY 1
"""


def _ficha_parts(conn: sa.Connection, faena_id: int) -> dict[str, Any]:
    params = {"id": faena_id}
    rcas = [
        {
            "rca": f"{r.number}/{r.year}",
            "name": r.name,
            "seia_expediente_id": r.seia_expediente_id,
            "fuente": _source(r),
        }
        for r in conn.execute(sa.text(_RCAS), params)
    ]
    inspections = [
        {"expediente": r.expediente, "year": r.year, "kind": r.kind, "fuente": _source(r)}
        for r in conn.execute(sa.text(_INSPECTIONS), params)
    ]
    proceedings = []
    for r in conn.execute(sa.text(_PROCEEDINGS), params):
        infringed = [row[0] for row in conn.execute(sa.text(_INFRINGED), {"id": r.id})]
        proceedings.append(
            {
                "expediente": r.expediente,
                "started_on": r.started_on.isoformat() if r.started_on else None,
                "ended_on": r.ended_on.isoformat() if r.ended_on else None,
                "status": r.status,
                "fine_utas": float(r.fine_utas) if r.fine_utas is not None else None,
                "paid": r.paid,
                "infringed_rcas": infringed,
                "fuente": _source(r),
            }
        )
    return {"rcas": rcas, "inspections": inspections, "proceedings": proceedings}


@app.get("/faenas/{faena_id}")
def get_ficha(faena_id: int, engine: sa.Engine = Depends(get_engine)) -> dict[str, Any]:
    with engine.connect() as conn:
        return {"faena": _faena(conn, faena_id), **_ficha_parts(conn, faena_id)}


@app.get("/faenas/{faena_id}/timeline")
def get_timeline(faena_id: int, engine: sa.Engine = Depends(get_engine)) -> list[dict[str, Any]]:
    with engine.connect() as conn:
        _faena(conn, faena_id)
        parts = _ficha_parts(conn, faena_id)
    events: list[dict[str, Any]] = []
    for r in parts["rcas"]:
        year = r["rca"].split("/")[1]
        events.append(
            {"date": f"{year}-01-01", "type": "rca", "label": f"RCA {r['rca']}: {r['name']}", "fuente": r["fuente"]}
        )
    for i in parts["inspections"]:
        events.append(
            {
                "date": f"{i['year']}-01-01",
                "type": "inspection",
                "label": f"Fiscalización {i['expediente']}",
                "fuente": i["fuente"],
            }
        )
    for p in parts["proceedings"]:
        label = f"Sancionatorio {p['expediente']}"
        if p["started_on"]:
            events.append(
                {"date": p["started_on"], "type": "sanction_start", "label": f"{label}: inicio", "fuente": p["fuente"]}
            )
        if p["ended_on"]:
            events.append(
                {
                    "date": p["ended_on"],
                    "type": "sanction_end",
                    "label": f"{label}: {p['status']}",
                    "fuente": p["fuente"],
                }
            )
    return sorted(events, key=lambda e: e["date"])
