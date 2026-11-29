"""The code legend: a short highlighted snippet with each syntax colour labelled, as SVG."""

from xml.sax.saxutils import escape

from penumbra.palette import Palette

# (text, role); None is plain text.
type Token = tuple[str, str | None]

# Each line's tokens, then the meanings labelled beside it.
SNIPPET: tuple[tuple[tuple[Token, ...], tuple[str, ...]], ...] = (
    ((("# Fetch a user, retrying on timeouts.", "syntax.comment"),), ("comment",)),
    (
        (
            ("def", "syntax.keyword"),
            (" ", None),
            ("fetch_user", "syntax.function"),
            ("(", None),
            ("user_id", "syntax.variable"),
            (": ", None),
            ("int", "syntax.type"),
            (") ", None),
            ("->", "syntax.operator"),
            (" ", None),
            ("User", "syntax.type"),
            (":", None),
        ),
        ("function", "type"),
    ),
    (
        (
            ("    ", None),
            ("for", "syntax.keyword"),
            (" attempt ", None),
            ("in", "syntax.keyword"),
            (" ", None),
            ("range", "syntax.function"),
            ("(", None),
            ("RETRIES", "syntax.constant"),
            ("):", None),
        ),
        ("keyword",),
    ),
    (
        (
            ("        user ", None),
            ("=", "syntax.operator"),
            (" cache.", None),
            ("get", "syntax.function"),
            ("(", None),
            ("user_id", "syntax.variable"),
            (")", None),
        ),
        ("parameter",),
    ),
    (
        (
            ("        ", None),
            ("if", "syntax.keyword"),
            (" user ", None),
            ("is not", "syntax.keyword"),
            (" ", None),
            ("None", "syntax.constant"),
            (":", None),
        ),
        (),
    ),
    ((("            ", None), ("return", "syntax.keyword"), (" user", None)), ()),
    (
        (
            ("        ", None),
            ("sleep", "syntax.function"),
            ("(", None),
            ("0.5", "syntax.constant"),
            (" ", None),
            ("*", "syntax.operator"),
            (" attempt)", None),
        ),
        ("number", "operator"),
    ),
    (
        (
            ("    ", None),
            ("raise", "syntax.keyword"),
            (" ", None),
            ("LookupError", "syntax.type"),
            ("(", None),
            ('"user not found"', "syntax.string"),
            (")", None),
        ),
        ("string",),
    ),
)
MEANINGS = {
    "comment": "syntax.comment",
    "keyword": "syntax.keyword",
    "function": "syntax.function",
    "type": "syntax.type",
    "parameter": "syntax.variable",
    "string": "syntax.string",
    "number": "syntax.constant",
    "operator": "syntax.operator",
}

FONT = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
FONT_SIZE = 15
# Every token starts at a fixed x, so the layout holds whichever monospace font loads.
CHAR_WIDTH = 9
LINE_HEIGHT = 28
PADDING = 32
GUTTER_CHARS = 4
CODE_CHARS = 44
LABEL_CHARS = 36
LABEL_STEP_CHARS = 18
TITLE_HEIGHT = 44
WIDTH = PADDING * 2 + CHAR_WIDTH * (GUTTER_CHARS + CODE_CHARS + LABEL_CHARS)
HEIGHT = TITLE_HEIGHT + PADDING + LINE_HEIGHT * len(SNIPPET)


def legend_svg(palette: Palette) -> str:
    roles = palette.roles
    colour_names = {hex_value: name for name, hex_value in palette.colours.items()}
    code_x = PADDING + CHAR_WIDTH * GUTTER_CHARS
    label_x = code_x + CHAR_WIDTH * CODE_CHARS
    divider_x = label_x - CHAR_WIDTH * 2
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" font-family="{FONT}" font-size="{FONT_SIZE}">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="12" fill="{roles["ui.background"]}" '
        f'stroke="{roles["ui.border"]}"/>',
        f'<text x="{PADDING}" y="{PADDING + 4}" fill="{roles["ui.text_bright"]}" '
        f'font-weight="bold">{escape(palette.name)}</text>',
        f'<line x1="{divider_x}" y1="{TITLE_HEIGHT + 8}" x2="{divider_x}" '
        f'y2="{HEIGHT - PADDING // 2}" stroke="{roles["ui.border"]}"/>',
    ]
    for number, (tokens, meanings) in enumerate(SNIPPET, start=1):
        y = TITLE_HEIGHT + PADDING + LINE_HEIGHT * (number - 1)
        parts.append(f'<text x="{PADDING}" y="{y}" fill="{roles["ui.invisible"]}">{number}</text>')
        spans = []
        column = 0
        for text, role in tokens:
            colour = roles[role] if role else roles["ui.text"]
            italic = ' font-style="italic"' if role and palette.styles.get(role) == "italic" else ""
            spans.append(
                f'<tspan x="{code_x + CHAR_WIDTH * column}" fill="{colour}"{italic}>'
                f"{escape(text)}</tspan>"
            )
            column += len(text)
        parts.append(f'<text y="{y}" xml:space="preserve">{"".join(spans)}</text>')
        for index, meaning in enumerate(meanings):
            x = label_x + CHAR_WIDTH * LABEL_STEP_CHARS * index
            colour = roles[MEANINGS[meaning]]
            parts.append(f'<circle cx="{x + 5}" cy="{y - 5}" r="5" fill="{colour}"/>')
            parts.append(
                f'<text x="{x + 16}" y="{y}"><tspan fill="{roles["ui.text"]}">{meaning}</tspan>'
                f'<tspan dx="8" fill="{roles["ui.text_muted"]}">{colour_names[colour]}</tspan>'
                "</text>"
            )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
