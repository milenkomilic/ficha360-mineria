from pathlib import Path

from ingestion.snifa.parser import (
    parse_instruments,
    parse_rca_search,
    parse_sanction_case,
)

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def read(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def test_rca_search_returns_five_centinela_rows():
    rows = parse_rca_search(read("rca_search_minera_centinela.html"))
    assert len(rows) == 5
    first = rows[0]
    assert first["nombre"] == "INTEGRACION MINERA CENTINELA"
    assert first["rca_numero"] == "215"
    assert first["rca_anio"] == 2015
    assert first["seia_expediente_id"] == "2130056928"
    assert first["unidad_fiscalizable_id"] == "11667"


def test_rca_search_row_without_unit_has_none():
    rows = parse_rca_search(read("rca_search_minera_centinela.html"))
    assert rows[4]["unidad_fiscalizable_id"] is None


def test_instruments_of_unit_include_esperanza_2008():
    rows = parse_instruments(read("unidad_fiscalizable_11667_instrumentos.html"))
    esperanza = [r for r in rows if r["nombre"] == "PROYECTO ESPERANZA"]
    assert len(esperanza) == 1
    assert esperanza[0]["rca_numero"] == "212"
    assert esperanza[0]["seia_expediente_id"] == "2353283"


def test_sanction_case_fields():
    case = parse_sanction_case(read("sancionatorio_ficha_3134.html"))
    assert case["expediente"] == "D-254-2022"
    assert case["fecha_inicio"] == "2022-12-06"
    assert case["fecha_termino"] == "2026-01-13"
    assert case["estado"] == "Terminado - Sanción"
    assert case["multa"] == "809 U.T.A."
    assert case["estado_pago"] == "Pagada"


def test_sanction_case_infringed_rca():
    from ingestion.snifa.parser import parse_infringed_rcas

    assert parse_infringed_rcas(read("sancionatorio_ficha_3134.html")) == ["31/1997"]


def test_unit_instruments_contain_infringed_rca():
    rows = parse_instruments(read("unidad_fiscalizable_11667_instrumentos.html"))
    keys = {(r["rca_numero"].lstrip("0"), r["rca_anio"]) for r in rows}
    assert ("31", 1997) in keys
