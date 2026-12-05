"""API tests against a real database loaded with the Centinela fixtures (needs Docker)."""

from collections.abc import Iterator

import pytest
import sqlalchemy as sa
from fastapi.testclient import TestClient

from api.app import app, get_engine
from ingestion.snifa.gold import load_unit
from tests.integration.test_snifa_gold_load import engine as engine  # noqa: F401  (pytest fixture)
from tests.integration.test_snifa_gold_load import make_bundle


@pytest.fixture(scope="module")
def client(engine: sa.Engine) -> Iterator[TestClient]:  # noqa: F811
    with engine.begin() as conn:
        load_unit(conn, make_bundle())
    app.dependency_overrides[get_engine] = lambda: engine
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_search_finds_centinela(client: TestClient) -> None:
    response = client.get("/faenas", params={"q": "centin"})
    assert response.status_code == 200
    assert [f["name"] for f in response.json()] == ["MINERA CENTINELA"]


def test_ficha_has_counts_and_sources(client: TestClient) -> None:
    faena_id = client.get("/faenas", params={"q": "centin"}).json()[0]["id"]
    ficha = client.get(f"/faenas/{faena_id}").json()
    assert ficha["faena"]["snifa_unit_id"] == "11667"
    assert len(ficha["inspections"]) == 6
    proceeding = ficha["proceedings"][0]
    assert proceeding["expediente"] == "D-254-2022" and proceeding["fine_utas"] == 809.0
    assert proceeding["infringed_rcas"] == ["31/1997"]
    for item in ficha["rcas"] + ficha["inspections"] + ficha["proceedings"]:
        assert item["fuente"]["url"].startswith("https://snifa.sma.gob.cl/")
        assert len(item["fuente"]["sha256"]) == 64


def test_timeline_is_sorted_and_cites_sources(client: TestClient) -> None:
    faena_id = client.get("/faenas", params={"q": "centin"}).json()[0]["id"]
    events = client.get(f"/faenas/{faena_id}/timeline").json()
    dates = [e["date"] for e in events]
    assert dates == sorted(dates)
    assert {"rca", "inspection", "sanction_start", "sanction_end"} <= {e["type"] for e in events}
    assert all(e["fuente"]["url"] for e in events)


def test_unknown_faena_is_404(client: TestClient) -> None:
    assert client.get("/faenas/999999").status_code == 404
