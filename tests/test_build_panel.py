import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "build_panel", Path(__file__).parent.parent / "tools" / "analysis" / "build_panel.py"
)
assert SPEC and SPEC.loader
build_panel = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_panel)


def test_iso_converts_snifa_dates() -> None:
    assert build_panel.iso("30-07-2020 00:00:00") == "2020-07-30"
    assert build_panel.iso("") == ""


def test_key_drops_float_suffix() -> None:
    assert build_panel.key("11667.0") == "11667"
    assert build_panel.key(" ") == ""


def test_number_accepts_comma_and_garbage() -> None:
    assert build_panel.number("809,5") == 809.5
    assert build_panel.number("n/a") == 0.0


def test_template_has_single_data_placeholder() -> None:
    template = (Path(build_panel.__file__).with_name("panel_template.html")).read_text(encoding="utf-8")
    assert template.count("/*__DATA__*/null") == 1
