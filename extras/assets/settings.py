"""Fonts, sizes and token mappings for the screenshots and cards. Colours come from colours.py."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Font:
    family: str
    files: dict[int, str]  # weight → file in resources/fonts/


# macOS window buttons; the same in every variant.
TRAFFIC_LIGHTS = ("#FF5F57", "#FEBC2E", "#28C840")

# Markdown tokens, as names from colours.SYNTAX.
MARKDOWN = {
    "heading": "variable",
    "bold": "number",
    "italic": "keyword",
    "code": "string",
    "link_text": "function",
    "link_url": "operator",
    "list_marker": "variable",
    "quote": "comment",
    "fence": "comment",  # the ``` lines and the language tag
    "table_pipe": "operator",
    "rule": "comment",
}

# CODE_FONT sets the editor and terminal, UI_FONT VS Code's own interface. Both are under the SIL
# Open Font License. To show code in another font, add its .woff2 files to resources/fonts/ and
# point CODE_FONT at them.
CODE_FONT = Font(
    "Martian Mono",
    {400: "martian-mono-latin-400-normal.woff2", 500: "martian-mono-latin-500-normal.woff2"},
)
UI_FONT = Font("Geist", {400: "geist-latin-400-normal.woff2", 500: "geist-latin-500-normal.woff2"})

DEFAULT_VARIANT = "penumbra"

SCREENSHOT_SIZE = (1280, 800)  # CSS pixels; --scale 2 renders 2560 by 1600
CARD_SIZE = (1040, 360)  # CSS pixels
CARD_SCALE = 1.5  # sharp on high-density screens at a README's width
CODE_FONT_SIZE = 12.5
CODE_LINE_HEIGHT = 20
TERMINAL_FONT_SIZE = 12
TERMINAL_LINE_HEIGHT = 19
UI_FONT_SIZE = 13
