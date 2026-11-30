"""Builds self-contained HTML pages for the screenshots and cards: fonts inlined, palette as
CSS variables."""

import base64
import html
import json
from collections.abc import Sequence
from functools import cache
from pathlib import Path

from penumbra.palette import Palette

import settings
from colours import css_colours

PACKAGE = Path(__file__).parent
TEMPLATES = PACKAGE / "templates"
RESOURCES = PACKAGE / "resources"
VENDOR = RESOURCES / "vendor"
MARKDOWN_RENDERER = VENDOR / "marked.umd.js"

# Codicon code points used by the templates (from @vscode/codicons, CC BY 4.0). Others are in
# @vscode/codicons' dist/codicon.css.
CODICONS = {
    "files": "eaf0",
    "search": "ea6d",
    "source-control": "ea68",
    "debug-alt": "eb91",
    "extensions": "eae6",
    "account": "eb99",
    "settings-gear": "eb51",
    "chevron-right": "eab6",
    "chevron-down": "eab4",
    "close": "ea76",
    "split-horizontal": "eb56",
    "ellipsis": "ea7c",
    "git-branch": "ec6f",
    "sync": "ea77",
    "error": "ea87",
    "warning": "ea6c",
    "bell": "eaa2",
    "check": "eab2",
    "terminal": "ea85",
    "add": "ea60",
    "trash": "ea81",
    "chevron-up": "eab7",
    "layout-sidebar-left": "ebf3",
    "layout-panel": "ebf2",
    "layout-sidebar-right": "ebf4",
    "arrow-left": "ea9b",
    "arrow-right": "ea9c",
    "open-preview": "eb28",
    "collapse-all": "eac5",
    "refresh": "eb37",
    "new-file": "ea7f",
    "new-folder": "ea80",
    "circle-filled": "ea71",
    "layout": "ebeb",
    "symbol-method": "ea8c",
    "symbol-class": "eb5b",
    "list-tree": "eb86",
}


def _data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


@cache
def font_css() -> str:
    out = [
        f"@font-face{{font-family:'{font.family}';font-style:normal;font-weight:{weight};"
        f"src:url({_data_uri(RESOURCES / 'fonts' / file, 'font/woff2')}) format('woff2');}}"
        for font in (settings.CODE_FONT, settings.UI_FONT)
        for weight, file in font.files.items()
    ]
    codicon = _data_uri(VENDOR / "codicon.ttf", "font/ttf")
    out.append(f"@font-face{{font-family:codicon;src:url({codicon}) format('truetype');}}")
    out.extend(f".ci-{name}::before{{content:'\\{cp}'}}" for name, cp in CODICONS.items())
    return "\n".join(out)


@cache
def file_icon_uri(name: str) -> str:
    return _data_uri(VENDOR / "icons" / f"{name}.svg", "image/svg+xml")


def css_vars(palette: Palette, width: int, height: int) -> str:
    colours = css_colours(palette)
    v = {
        "w": f"{width}px",
        "h": f"{height}px",
        "font-code": f"'{settings.CODE_FONT.family}', ui-monospace, monospace",
        "font-ui": f"'{settings.UI_FONT.family}', system-ui, sans-serif",
        "code-size": f"{settings.CODE_FONT_SIZE}px",
        "code-lh": f"{settings.CODE_LINE_HEIGHT}px",
        "term-size": f"{settings.TERMINAL_FONT_SIZE}px",
        "term-lh": f"{settings.TERMINAL_LINE_HEIGHT}px",
        "ui-size": f"{settings.UI_FONT_SIZE}px",
        "gutter-w": "calc(4ch + 34px)",
        "minimap-w": "92px",
    }
    v.update(colours)
    v.update({f"tl-{i + 1}": c for i, c in enumerate(settings.TRAFFIC_LIGHTS)})
    v.update({f"md-{k.replace('_', '-')}": colours[r] for k, r in settings.MARKDOWN.items()})
    return ":root{" + ";".join(f"--{k}:{val}" for k, val in v.items()) + "}"


def document(
    body: str,
    palette: Palette,
    width: int,
    height: int,
    stylesheet: Path,
    libraries: Sequence[Path] = (),
) -> str:
    """A whole HTML page around body, styled by base.css and stylesheet; libraries are scripts
    the page needs before the highlighter, such as MARKDOWN_RENDERER for preview panes."""
    styles = [font_css(), css_vars(palette, width, height)]
    styles += [path.read_text(encoding="utf-8") for path in (TEMPLATES / "base.css", stylesheet)]
    scripts = list(libraries)
    scripts += [TEMPLATES / "highlight.js", TEMPLATES / "editor.js"]
    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        + "".join(f"<style>{s}</style>" for s in styles)
        + f"</head><body>{body}"
        + "".join(f"<script>{path.read_text(encoding='utf-8')}</script>" for path in scripts)
        + "</body></html>"
    )


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def attr_json(obj: object) -> str:
    return esc(json.dumps(obj))


def ci(name: str, cls: str = "") -> str:
    return f'<i class="ci ci-{name}{(" " + cls) if cls else ""}"></i>'


def fi(icon: str) -> str:
    return f'<i class="fi" style="background-image:url({file_icon_uri(icon)})"></i>'
