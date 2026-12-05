from datetime import UTC, datetime
from pathlib import Path

import pytest

from ingestion.bronze import bronze_key
from ingestion.snifa.client import PoliteClient
from ingestion.snifa.parser import FormatChangedError, parse_rca_search
from ingestion.snifa.silver import to_silver_rcas

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def test_bronze_key_is_content_addressed_and_dated() -> None:
    captured = datetime(2026, 12, 5, 10, 0, tzinfo=UTC)
    key = bronze_key("snifa", captured, b"hello", "html")
    assert key == ("bronze/snifa/2026/12/05/2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824.html")


def test_same_content_same_key() -> None:
    d1 = datetime(2026, 12, 5, tzinfo=UTC)
    assert bronze_key("snifa", d1, b"x", "html") == bronze_key("snifa", d1, b"x", "html")


def test_silver_accepts_valid_rcas_and_quarantines_invalid() -> None:
    good = {
        "nombre": "INTEGRACION MINERA CENTINELA",
        "titular": "MINERA CENTINELA",
        "rca_numero": "0058",
        "rca_anio": 2019,
        "seia_expediente_id": "2140811184",
    }
    bad = {**good, "rca_numero": "", "nombre": "SIN NUMERO"}
    valid, quarantine = to_silver_rcas([good, bad])
    assert [r.rca_key for r in valid] == ["58/2019"]
    assert len(quarantine) == 1
    assert quarantine[0]["row"]["nombre"] == "SIN NUMERO"
    assert "rca_numero" in quarantine[0]["error"]


def test_silver_on_real_fixture_has_no_quarantine() -> None:
    rows = parse_rca_search((FIXTURES / "rca_search_minera_centinela.html").read_text(encoding="utf-8"))
    valid, quarantine = to_silver_rcas(rows)
    assert len(valid) + len(quarantine) == 5
    assert valid


def test_format_change_raises_instead_of_returning_empty() -> None:
    with pytest.raises(FormatChangedError):
        parse_rca_search("<html><body><p>Mantenimiento</p></body></html>")


class FakeResponse:
    def __init__(self, status_code: int, content: bytes = b"ok") -> None:
        self.status_code = status_code
        self.content = content


def test_client_throttles_and_sets_user_agent() -> None:
    sleeps: list[float] = []
    calls: list[dict[str, object]] = []

    def fake_request(method: str, url: str, **kwargs: object) -> FakeResponse:
        calls.append({"method": method, "url": url, **kwargs})
        return FakeResponse(200)

    clock = iter([100.0, 100.5, 101.0, 105.0])
    client = PoliteClient(request=fake_request, sleep=sleeps.append, now=lambda: next(clock), min_interval=3.0)
    client.get("https://snifa.sma.gob.cl/a")
    client.get("https://snifa.sma.gob.cl/b")
    assert len(sleeps) == 1 and sleeps[0] == pytest.approx(2.5)
    headers = calls[0]["headers"]
    assert isinstance(headers, dict) and "ficha360-research" in headers["User-Agent"]


def test_client_refuses_other_hosts() -> None:
    client = PoliteClient(request=lambda *a, **k: FakeResponse(200), sleep=lambda s: None, now=lambda: 0.0)
    with pytest.raises(ValueError):
        client.get("https://seia.sea.gob.cl/")
