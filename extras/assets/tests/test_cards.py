import html
import json
import re

import pytest
from penumbra.palette import Palette

from page import TEMPLATES
from variants.cards import STYLESHEET, build


@pytest.mark.parametrize("slug", ["penumbra", "penumbra-light"])
def test_defines_every_css_variable_the_card_uses(slug: str, palettes: dict[str, Palette]) -> None:
    templates = "".join(
        path.read_text(encoding="utf-8") for path in [*TEMPLATES.iterdir(), STYLESHEET]
    )
    used = set(re.findall(r"var\(--([\w-]+)", templates))

    page = build(palettes[slug])

    assert sorted(used - set(re.findall(r"--([\w-]+):", page))) == []


def test_titles_the_card_with_the_variant_name_and_appearance(
    palettes: dict[str, Palette],
) -> None:
    page = build(palettes["penumbra-light"])

    assert ">Penumbra Light<" in page
    assert ">light<" in page


@pytest.mark.parametrize(
    ("meaning", "name", "hex_value"),
    [
        ("keyword", "prominence", "#E28AD8"),
        ("function", "sky", "#80ACF8"),
        ("type", "gold", "#EACB72"),
        ("string", "aurora", "#8CCB6A"),
        ("number", "horizon", "#F09C5B"),
        ("parameter", "chromosphere", "#F37574"),
        ("operator", "diamond", "#62CBD0"),
        ("comment", "earthshine", "#918CB8"),
    ],
)
def test_names_each_meaning_with_its_colour_and_hex(
    meaning: str, name: str, hex_value: str, palettes: dict[str, Palette]
) -> None:
    page = build(palettes["penumbra"])

    assert re.search(f">{meaning}<.*?>{name}<.*?>{hex_value}<", page)


def test_shows_every_palette_colour_in_the_strip(palettes: dict[str, Palette]) -> None:
    penumbra = palettes["penumbra"]

    page = build(penumbra)

    strip = page[page.index('class="card-strip"') :]
    assert re.findall(r"background:(#[0-9A-F]{6})", strip) == list(penumbra.colours.values())


def test_shows_the_backoff_class_from_line_10_to_19(palettes: dict[str, Palette]) -> None:
    page = build(palettes["penumbra"])

    [raw] = re.findall(r'data-snippet="([^"]*)"', page)
    snippet = json.loads(html.unescape(raw))
    lines = snippet["code"].split("\n")
    assert (snippet["firstLine"], lines[0], len(lines)) == (10, "@dataclass(frozen=True)", 10)
