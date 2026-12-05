from pathlib import Path

from ingestion.snifa.link_unit import link, to_markdown

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def test_sanction_links_to_el_tesoro_rca_1997():
    rows = link(
        (FIXTURES / "unidad_fiscalizable_11667_instrumentos.html").read_text(encoding="utf-8"),
        (FIXTURES / "sancionatorio_ficha_3134.html").read_text(encoding="utf-8"),
    )
    linked = [r for r in rows if r["sancionatorio"]]
    assert [(r["rca"], r["sancionatorio"]) for r in linked] == [("31/1997", "D-254-2022")]


def test_markdown_table_carries_traceability_columns():
    rows = link(
        (FIXTURES / "unidad_fiscalizable_11667_instrumentos.html").read_text(encoding="utf-8"),
        (FIXTURES / "sancionatorio_ficha_3134.html").read_text(encoding="utf-8"),
    )
    meta = {
        "fuente": "SNIFA",
        "url": "https://snifa.sma.gob.cl/UnidadFiscalizable/Ficha/11667",
        "fecha_captura": "2026-12-04",
        "hash": "457da2e5f5a3df71fdbab8446ca84efa6b7880779efd16081bbb04e4adb6773c",
    }
    tabla = to_markdown(rows, meta=meta)
    cabecera = tabla.splitlines()[0]
    assert "| Fuente |" in cabecera and "| URL |" in cabecera
    assert "| Fecha de captura |" in cabecera and "| Hash |" in cabecera
    filas = tabla.splitlines()[2:]
    assert filas and all("SNIFA" in f and "2026-12-04" in f and meta["hash"] in f for f in filas)
