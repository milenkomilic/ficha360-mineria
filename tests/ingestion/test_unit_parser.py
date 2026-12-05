from pathlib import Path

from ingestion.snifa.parser import parse_inspection, parse_unit_header, parse_unit_links

FIXTURES = Path(__file__).parent.parent / "fixtures" / "snifa"


def read(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def test_unit_header() -> None:
    header = parse_unit_header(read("unidad_fiscalizable_11667_cabecera_enlaces.html"))
    assert header == {
        "name": "MINERA CENTINELA",
        "comuna": "Sierra Gorda",
        "region": "Región de Antofagasta",
        "category": "Minería",
    }


def test_unit_links_list_six_inspections_and_one_proceeding() -> None:
    links = parse_unit_links(read("unidad_fiscalizable_11667_cabecera_enlaces.html"))
    assert [i["snifa_id"] for i in links["inspections"]] == [
        "1001041",
        "1001697",
        "1001940",
        "4040587",
        "1042231",
        "1051384",
    ]
    assert links["inspections"][0]["expediente"] == "DFZ-2014-110-II-RCA-IA"
    assert links["inspections"][0]["year"] == 2014
    assert links["proceedings"] == ["3134"]


def test_inspection_page() -> None:
    page = parse_inspection(read("fiscalizacion_ficha_1001041.html"))
    assert page == {"expediente": "DFZ-2014-110-II-RCA-IA", "kind": "Inspección Ambiental", "year": 2014}
