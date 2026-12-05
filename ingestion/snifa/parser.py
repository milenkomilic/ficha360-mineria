"""Parsers for SNIFA (SMA) HTML pages. Pure functions: HTML string in, dicts out."""

import html
import re
from typing import Any

_ROW = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S)
_CELL = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S)
_TAG = re.compile(r"<[^>]+>")
_SEIA_ID = re.compile(r"id_expediente=(\d+)")
_UNIT_ID = re.compile(r"/UnidadFiscalizable/Ficha/(\d+)")


def _text(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG.sub(" ", fragment))).strip()


def _cells(row: str) -> list[str]:
    return [_text(c) for c in _CELL.findall(row)]


def _first(pattern: re.Pattern[str], text: str) -> str | None:
    match = pattern.search(text)
    return match.group(1) if match else None


def _iso_date(dmy: str) -> str:
    day, month, year = dmy.split("-")
    return f"{year}-{month}-{day}"


class FormatChangedError(ValueError):
    """The page no longer has the structure the parser expects (SNIFA changed its HTML)."""


def parse_rca_search(page: str) -> list[dict[str, Any]]:
    """Rows of the RCA search result (POST /Instrumento/Resultado)."""
    if "Resoluci" not in page or "<table" not in page:
        raise FormatChangedError("RCA search page: expected results table not found")
    rows = []
    for row in _ROW.findall(page):
        cells = _cells(row)
        if len(cells) < 14 or not cells[0].isdigit():
            continue
        rows.append(
            {
                "nombre": cells[1],
                "unidad_fiscalizable": cells[2] or None,
                "titular": cells[3],
                "region": cells[4],
                "rca_numero": cells[5],
                "rca_anio": int(cells[6]),
                "via_ingreso": cells[9],
                "fase": cells[11],
                "fiscalizado": cells[12] == "SI",
                "sancionado": cells[13] == "SI",
                "seia_expediente_id": _first(_SEIA_ID, row),
                "unidad_fiscalizable_id": _first(_UNIT_ID, row),
            }
        )
    return rows


def parse_instruments(page: str) -> list[dict[str, Any]]:
    """Instruments table of a unidad fiscalizable page (/UnidadFiscalizable/Ficha/<id>)."""
    rows = []
    for row in _ROW.findall(page):
        cells = _cells(row)
        if len(cells) != 6 or "Calificaci" not in cells[0]:
            continue
        rows.append(
            {
                "tipo": cells[0],
                "rca_numero": cells[1],
                "rca_anio": int(cells[2]),
                "nombre": cells[3],
                "titular": cells[4],
                "seia_expediente_id": _first(_SEIA_ID, row),
            }
        )
    return rows


def parse_sanction_case(page: str) -> dict[str, Any]:
    """Header of a sanction proceeding page (/Sancionatorio/Ficha/<id>)."""
    lines = [
        line.strip()
        for line in html.unescape(_TAG.sub("\n", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S))).split(
            "\n"
        )
        if line.strip()
    ]

    def after(label: str) -> str:
        return lines[lines.index(label) + 1]

    return {
        "expediente": next(line.split(":", 1)[1].strip() for line in lines if line.startswith("Expediente:")),
        "fecha_inicio": _iso_date(after("Fecha Inicio :")),
        "fecha_termino": _iso_date(after("Fecha Término:")),
        "estado": after("Estado:"),
        "multa": after("Multa:"),
        "estado_pago": after("Estado Pago :"),
    }


def parse_infringed_rcas(page: str) -> list[str]:
    """Unique 'N/YYYY' RCA references infringed in a sanction proceeding page."""
    return sorted(set(re.findall(r"RCA:\s*(\d+/\d{4})", html.unescape(page))))
