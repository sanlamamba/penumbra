import re
from pathlib import Path
from xml.parsers import expat

from penumbra.legend import legend_svg
from penumbra.palette import parse_palette

PALETTE = parse_palette(
    (Path(__file__).parents[1] / "palettes" / "penumbra.toml").read_text(encoding="utf-8")
)

type Element = tuple[str, dict[str, str]]


def elements(svg: str) -> list[Element]:
    """Every element's tag and attributes, in document order; raises on malformed XML."""
    found: list[Element] = []
    parser = expat.ParserCreate()
    parser.StartElementHandler = lambda tag, attributes: found.append((tag, attributes))
    last_chunk = True
    parser.Parse(svg, last_chunk)
    return found


def test_is_svg() -> None:
    tag, attributes = elements(legend_svg(PALETTE))[0]

    assert (tag, attributes["xmlns"]) == ("svg", "http://www.w3.org/2000/svg")


def test_draws_on_the_palette_background() -> None:
    background = next(
        attributes for tag, attributes in elements(legend_svg(PALETTE)) if tag == "rect"
    )

    assert background["fill"] == PALETTE.roles["ui.background"]


def test_uses_only_palette_colours() -> None:
    fills = set(re.findall(r'(?:fill|stroke)="(#[0-9A-F]{6})"', legend_svg(PALETTE)))

    assert fills <= set(PALETTE.colours.values())


def test_labels_every_syntax_meaning_with_its_colour_name() -> None:
    svg = legend_svg(PALETTE)

    labels = [
        ("comment", "earthshine"),
        ("keyword", "prominence"),
        ("function", "sky"),
        ("type", "gold"),
        ("parameter", "chromosphere"),
        ("string", "aurora"),
        ("number", "horizon"),
        ("operator", "diamond"),
    ]
    assert [
        label for label in labels if f">{label[0]}<" not in svg or f">{label[1]}<" not in svg
    ] == []


def test_sets_italic_roles_in_italic() -> None:
    comment = PALETTE.roles["syntax.comment"]

    spans = [
        attributes
        for tag, attributes in elements(legend_svg(PALETTE))
        if tag == "tspan" and attributes["fill"] == comment
    ]

    assert spans
    assert {span.get("font-style") for span in spans} == {"italic"}


def test_keeps_upright_roles_upright() -> None:
    function = PALETTE.roles["syntax.function"]

    spans = [
        attributes
        for tag, attributes in elements(legend_svg(PALETTE))
        if tag == "tspan" and attributes["fill"] == function
    ]

    assert spans
    assert {span.get("font-style") for span in spans} == {None}


def test_places_each_token_at_its_own_column_so_any_monospace_font_aligns() -> None:
    svg = legend_svg(PALETTE)

    # Padding 32 + a 4-character gutter + 4 characters ("def "), at 9 px each.
    assert re.findall(r'<tspan x="(\d+)"[^>]*>fetch_user<', svg) == ["104"]
