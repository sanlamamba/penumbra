"""A card per variant: a highlighted snippet, what each colour means, and the whole palette."""

from pathlib import Path

from penumbra.palette import Palette

import settings
from page import RESOURCES, attr_json, document, esc

STYLESHEET = Path(__file__).parent / "card.css"
# The Backoff class from the Python screenshot's sample: it has every token the legend names.
SNIPPET = "retry.py"
FIRST_LINE, LAST_LINE = 10, 19
MEANINGS = (
    ("keyword", "syntax.keyword"),
    ("function", "syntax.function"),
    ("type", "syntax.type"),
    ("string", "syntax.string"),
    ("number", "syntax.constant"),
    ("parameter", "syntax.variable"),
    ("operator", "syntax.operator"),
    ("comment", "syntax.comment"),
)


def build(palette: Palette) -> str:
    """The card's page, in palette's colours, at settings.CARD_SIZE CSS pixels."""
    width, height = settings.CARD_SIZE
    lines = (RESOURCES / "samples" / SNIPPET).read_text(encoding="utf-8").splitlines()
    snippet = {
        "code": "\n".join(lines[FIRST_LINE - 1 : LAST_LINE]),
        "lang": "python",
        "firstLine": FIRST_LINE,
    }
    names = {hex_value: name for name, hex_value in palette.colours.items()}
    legend = "".join(
        f'<li><i class="dot" style="background:{palette.roles[role]}"></i>'
        f'<span class="meaning">{meaning}</span>'
        f'<span class="name">{names[palette.roles[role]]}</span>'
        f'<span class="hex">{palette.roles[role]}</span></li>'
        for meaning, role in MEANINGS
    )
    strip = "".join(f'<i style="background:{colour}"></i>' for colour in palette.colours.values())
    body = (
        '<div class="card"><div class="card-bar"><div class="lights"><i></i><i></i><i></i></div>'
        f'<span class="title">{esc(palette.name)}</span>'
        f'<span class="appearance">{palette.appearance}</span></div>'
        f'<div class="card-main"><div class="card-code" data-snippet="{attr_json(snippet)}"></div>'
        f'<ul class="card-legend">{legend}</ul></div>'
        f'<div class="card-strip">{strip}</div></div>'
    )
    return document(body, palette, width, height, STYLESHEET)
