import csv
from pathlib import Path

import pytest

from ingestion.resolution import FaenaRef, normalize_name, resolve

FAENAS = [
    FaenaRef(1, "Minera Centinela", "Sierra Gorda", "Región de Antofagasta"),
    FaenaRef(2, "Minera Escondida", "Antofagasta", "Región de Antofagasta"),
    FaenaRef(3, "Minera Spence", "Sierra Gorda", "Región de Antofagasta"),
    FaenaRef(4, "Radomiro Tomic", "Calama", "Región de Antofagasta"),
    FaenaRef(5, "Minera Gabriela Mistral", "Sierra Gorda", "Región de Antofagasta"),
]
GOLDEN = Path(__file__).parent.parent / "golden" / "faena_matches.csv"


def test_normalize_strips_accents_legal_suffixes_and_noise() -> None:
    assert normalize_name("  División Radomiro  Tomic S.A. ") == "radomiro tomic"
    assert normalize_name("MINERA ESCONDIDA LTDA") == "escondida"
    assert normalize_name("Minera Centinela (Antofagasta Minerals)") == "centinela"


def test_known_alias_links_with_full_confidence() -> None:
    decision = resolve("Cualquier cosa", None, FAENAS, known_aliases={"cualquier cosa": 4})
    assert (decision.status, decision.faena_id, decision.score) == ("auto", 4, 1.0)


def test_close_name_with_matching_comuna_is_auto() -> None:
    decision = resolve("MINERA CENTINELA", "Sierra Gorda", FAENAS)
    assert decision.status == "auto" and decision.faena_id == 1


def test_ambiguous_goes_to_manual_review() -> None:
    decision = resolve("Centinela Norte", "Calama", FAENAS)
    assert decision.status in ("pending_review", "new")
    assert decision.status != "auto"


def test_golden_set_precision_is_at_least_95_percent() -> None:
    rows = [r for r in csv.reader(GOLDEN.read_text(encoding="utf-8").splitlines()) if r and not r[0].startswith("#")]
    by_name = {f.name: f.id for f in FAENAS}
    correct = 0
    for name, comuna, expected in rows:
        decision = resolve(name, comuna or None, FAENAS)
        if expected == "NEW":
            correct += decision.status != "auto"  # never link something that is not a known faena
        else:
            correct += decision.status == "auto" and decision.faena_id == by_name[expected]
    assert len(rows) >= 14
    assert correct / len(rows) >= 0.95, f"{correct}/{len(rows)}"


@pytest.mark.parametrize("name", ["", "   ", "S.A."])
def test_empty_names_never_match(name: str) -> None:
    assert resolve(name, "Sierra Gorda", FAENAS).status == "new"
