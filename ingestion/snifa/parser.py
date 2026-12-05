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


def _lines(page: str) -> list[str]:
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)
    return [line.strip() for line in html.unescape(_TAG.sub("\n", body)).split("\n") if line.strip()]


def parse_unit_header(page: str) -> dict[str, Any]:
    """Name, comuna, region and category of a unidad fiscalizable page."""
    match = re.search(r"<h3>([^<]+)</h3>\s*<h4><b>Comuna:</b>([^<]*)</h4>\s*<h4><b>Regi[^<]*</b>([^<]*)</h4>", page)
    category = re.search(r"<b>Categor[^<]*</b>\s*([^<\s][^<]*)", page)
    if not match or not category:
        raise FormatChangedError("Unit page: header block not found")
    name, comuna, region = (html.unescape(g).strip() for g in match.groups())
    return {"name": name, "comuna": comuna, "region": region, "category": html.unescape(category.group(1)).strip()}


def parse_unit_links(page: str) -> dict[str, Any]:
    """Inspections (id, expediente, year) and sanction proceeding ids listed on a unit page."""
    inspections = []
    for row in _ROW.findall(page):
        snifa_id = _first(re.compile(r"/Fiscalizacion/Ficha/(\d+)"), row)
        cells = _cells(row)
        if snifa_id and len(cells) >= 2 and cells[1].isdigit():
            inspections.append({"snifa_id": snifa_id, "expediente": cells[0], "year": int(cells[1])})
    proceedings = re.findall(r"/Sancionatorio/Ficha/(\d+)", page)
    return {"inspections": inspections, "proceedings": list(dict.fromkeys(proceedings))}


def parse_inspection(page: str) -> dict[str, Any]:
    """Header of an inspection page (/Fiscalizacion/Ficha/<id>)."""
    lines = _lines(page)

    def after(label: str) -> str:
        return lines[lines.index(label) + 1]

    expediente = next(line.split(":", 1)[1].strip() for line in lines if line.startswith("Expediente:"))
    return {
        "expediente": expediente,
        "kind": after("Tipo de fiscalización:"),
        "year": int(after("Año de ejecución:")),
    }
