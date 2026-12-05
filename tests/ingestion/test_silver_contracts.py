"""Contratos Silver de sancionatorios y fiscalizaciones (T-018).

Usa golden files: los HTML reales guardados en tests/fixtures/snifa/.
"""

from pathlib import Path

from ingestion.snifa.parser import parse_infringed_rcas, parse_inspection, parse_sanction_case
from ingestion.snifa.silver import (
    FiscalizacionRecord,
    SancionRecord,
    to_silver_fiscalizaciones,
    to_silver_sanciones,
)

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def _read(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def _sancion_row() -> dict:
    case = parse_sanction_case(_read("sancionatorio_ficha_3134.html"))
    return {**case, "rcas_infringidas": parse_infringed_rcas(_read("sancionatorio_ficha_3134.html"))}


def test_sancion_golden_file_is_valid_and_has_uta_as_integer() -> None:
    valid, quarantine = to_silver_sanciones([_sancion_row()])
    assert quarantine == []
    assert len(valid) == 1
    assert isinstance(valid[0], SancionRecord)
    assert valid[0].expediente == "D-254-2022"
    assert valid[0].multa_uta == 809
    assert valid[0].rcas_infringidas == ["31/1997"]


def test_sancion_with_end_before_start_is_quarantined() -> None:
    row = _sancion_row() | {"fecha_inicio": "2026-02-01", "fecha_termino": "2026-01-13"}
    valid, quarantine = to_silver_sanciones([row])
    assert valid == []
    assert "fecha_termino" in quarantine[0]["error"]


def test_sancion_with_unparseable_fine_is_quarantined_not_dropped() -> None:
    row = _sancion_row() | {"multa": "sin monto"}
    valid, quarantine = to_silver_sanciones([row])
    assert valid == []
    assert len(quarantine) == 1
    assert quarantine[0]["row"]["multa"] == "sin monto"


def test_sancion_with_bad_expediente_pattern_is_quarantined() -> None:
    row = _sancion_row() | {"expediente": "XX"}
    valid, quarantine = to_silver_sanciones([row])
    assert valid == [] and len(quarantine) == 1


def test_fiscalizacion_golden_file_is_valid() -> None:
    row = parse_inspection(_read("fiscalizacion_ficha_1001041.html"))
    valid, quarantine = to_silver_fiscalizaciones([row])
    assert quarantine == []
    assert isinstance(valid[0], FiscalizacionRecord)
    assert valid[0].expediente == "DFZ-2014-110-II-RCA-IA"
    assert valid[0].year == 2014


def test_fiscalizacion_with_year_out_of_range_is_quarantined() -> None:
    row = parse_inspection(_read("fiscalizacion_ficha_1001041.html")) | {"year": 1850}
    valid, quarantine = to_silver_fiscalizaciones([row])
    assert valid == [] and len(quarantine) == 1
