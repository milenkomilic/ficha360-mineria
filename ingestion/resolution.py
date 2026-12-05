"""Entity resolution: link a name found in a source to a known faena (diagram 03).

Order: known alias (full confidence) -> scored name match -> manual review queue.
Names are never linked silently below AUTO_THRESHOLD: a human decides (human-in-the-loop).
"""

import re
import unicodedata
from dataclasses import dataclass
from difflib import SequenceMatcher

AUTO_THRESHOLD = 0.90
REVIEW_THRESHOLD = 0.60
COMUNA_BONUS = 0.05
COMUNA_PENALTY = 0.15

_NOISE = {"minera", "compania", "contractual", "division", "sa", "s", "a", "spa", "ltda", "limitada", "cia", "de", "la"}


@dataclass(frozen=True)
class FaenaRef:
    id: int
    name: str
    comuna: str | None
    region: str | None


@dataclass(frozen=True)
class Decision:
    status: str  # auto | pending_review | new
    faena_id: int | None
    score: float


def _ascii(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def normalize_name(name: str) -> str:
    text = re.sub(r"\([^)]*\)", " ", _ascii(name).lower())
    tokens = re.findall(r"[a-z0-9]+", text)
    return " ".join(t for t in tokens if t not in _NOISE)


def _score(name: str, comuna: str | None, faena: FaenaRef) -> float:
    score = SequenceMatcher(None, name, normalize_name(faena.name)).ratio()
    if comuna and faena.comuna:
        same = normalize_name(comuna) == normalize_name(faena.comuna)
        score += COMUNA_BONUS if same else -COMUNA_PENALTY
    return max(0.0, min(1.0, score))


def resolve(
    name: str,
    comuna: str | None,
    faenas: list[FaenaRef],
    known_aliases: dict[str, int] | None = None,
) -> Decision:
    normalized = normalize_name(name)
    if not normalized:
        return Decision("new", None, 0.0)
    if known_aliases and normalized in known_aliases:
        return Decision("auto", known_aliases[normalized], 1.0)
    scored = sorted(((_score(normalized, comuna, f), f.id) for f in faenas), reverse=True)
    if not scored:
        return Decision("new", None, 0.0)
    best, faena_id = scored[0]
    if len(scored) > 1 and scored[1][0] >= AUTO_THRESHOLD:  # two strong candidates: ambiguous
        return Decision("pending_review", faena_id, best)
    if best >= AUTO_THRESHOLD:
        return Decision("auto", faena_id, best)
    if best >= REVIEW_THRESHOLD:
        return Decision("pending_review", faena_id, best)
    return Decision("new", None, best)
