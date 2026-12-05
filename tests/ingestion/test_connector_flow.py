from datetime import datetime
from pathlib import Path
from typing import Any

from ingestion.snifa.client import PoliteClient
from ingestion.snifa.connector import search_rcas

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


class FakeResponse:
    def __init__(self, status_code: int, content: bytes) -> None:
        self.status_code = status_code
        self.content = content


class MemoryStore:
    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}

    def put(self, key: str, content: bytes, url: str, captured_at: datetime) -> None:
        self.objects[key] = content


def make_client(body: bytes, sent: list[dict[str, Any]] | None = None) -> PoliteClient:
    def fake_request(method: str, url: str, **kwargs: Any) -> FakeResponse:
        if sent is not None:
            sent.append(kwargs["data"])
        return FakeResponse(200, body)

    return PoliteClient(request=fake_request, sleep=lambda s: None, now=lambda: 0.0)


def test_search_stores_raw_page_then_returns_validated_rcas() -> None:
    body = (FIXTURES / "rca_search_minera_centinela.html").read_bytes()
    sent: list[dict[str, Any]] = []
    store = MemoryStore()
    result = search_rcas(make_client(body, sent), store, "Minera Centinela", "3")
    assert list(store.objects.values()) == [body]
    assert result.bronze_key in store.objects
    assert len(result.valid) + len(result.quarantine) == 5
    assert sent[0]["region"] == "3" and sent[0]["sancion"] == ""  # every field is sent


def test_format_change_is_quarantined_but_raw_is_kept() -> None:
    store = MemoryStore()
    result = search_rcas(make_client(b"<html>Mantenimiento</html>"), store, "x", "3")
    assert result.valid == []
    assert "expected results table" in result.quarantine[0]["error"]
    assert len(store.objects) == 1
