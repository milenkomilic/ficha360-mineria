"""SNIFA connector: fetch RCA search -> Bronze (raw) -> parse -> Silver (validated) + quarantine."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any

from ingestion.bronze import BronzeStore, bronze_key
from ingestion.snifa.client import PoliteClient
from ingestion.snifa.parser import FormatChangedError, parse_rca_search
from ingestion.snifa.silver import RcaRecord, to_silver_rcas

SEARCH_URL = "https://snifa.sma.gob.cl/Instrumento/Resultado"
# SNIFA ignores the filter unless every form field is sent, even empty ones.
SEARCH_FIELDS = ("numero", "idSea", "via", "tipologia", "fase", "fiscalizacion", "sancion")


@dataclass
class RcaResult:
    bronze_key: str
    valid: list[RcaRecord] = field(default_factory=list)
    quarantine: list[dict[str, Any]] = field(default_factory=list)


def search_rcas(client: PoliteClient, store: BronzeStore, name: str, region: str) -> RcaResult:
    form = {"nombre": name, "region": region, **dict.fromkeys(SEARCH_FIELDS, "")}
    captured_at = datetime.now(UTC)
    response = client.post(SEARCH_URL, data=form)
    if response.status_code != 200:
        raise RuntimeError(f"SNIFA answered HTTP {response.status_code}")
    key = bronze_key("snifa", captured_at, response.content, "html")
    store.put(key, response.content, SEARCH_URL, captured_at)  # raw first, so it can always be reprocessed
    result = RcaResult(bronze_key=key)
    try:
        rows = parse_rca_search(response.content.decode("utf-8"))
    except FormatChangedError as error:
        result.quarantine.append({"row": {"bronze_key": key}, "error": str(error)})
        return result
    result.valid, result.quarantine = to_silver_rcas(rows)
    return result
