from pathlib import Path

from ingestion.snifa.link_unit import link

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def test_sanction_links_to_el_tesoro_rca_1997():
    rows = link(
        (FIXTURES / "unidad_fiscalizable_11667_instrumentos.html").read_text(encoding="utf-8"),
        (FIXTURES / "sancionatorio_ficha_3134.html").read_text(encoding="utf-8"),
    )
    linked = [r for r in rows if r["sancionatorio"]]
    assert [(r["rca"], r["sancionatorio"]) for r in linked] == [("31/1997", "D-254-2022")]
