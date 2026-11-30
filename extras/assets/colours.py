"""A variant's screenshot colours, as CSS variables.

Workbench colours come from the same code that writes the VS Code theme (penumbra.vscode), so a
screenshot shows exactly what the extension ships.
"""

from penumbra.palette import Palette
from penumbra.vscode import color_theme

# CSS variable → palette role, for the highlighter's token classes.
SYNTAX = {
    "keyword": "syntax.keyword",
    "function": "syntax.function",
    "string": "syntax.string",
    "number": "syntax.constant",
    "type": "syntax.type",
    "variable": "syntax.variable",
    "operator": "syntax.operator",
    "comment": "syntax.comment",
    "text": "ui.text",
    "fg": "ui.text",
}

# CSS variable → the VS Code colour that part of the window uses.
WORKBENCH = {
    "bg": "editor.background",
    "chrome": "sideBar.background",
    "heading": "tab.activeForeground",
    "muted": "tab.inactiveForeground",
    "dim": "activityBar.inactiveForeground",
    "accent": "focusBorder",
    "border": "panel.border",
    "ln": "editorLineNumber.foreground",
    "ln-active": "editorLineNumber.activeForeground",
    "current-line": "editor.lineHighlightBackground",
    "selection": "editor.selectionBackground",
    "word-hl": "editor.wordHighlightBackground",
    "indent": "editorIndentGuide.background1",
    "indent-active": "editorIndentGuide.activeBackground1",
    "cursor": "editorCursor.foreground",
    "list-active": "list.activeSelectionBackground",
    "input": "input.background",
    "widget": "editorWidget.background",
    "widget-border": "editorWidget.border",
    "shadow": "widget.shadow",
    "badge-bg": "badge.background",
    "badge-fg": "badge.foreground",
    "button-bg": "button.background",
    "button-fg": "button.foreground",
    "minimap-slider": "scrollbarSlider.background",  # the theme leaves minimapSlider to VS Code
    "git-added": "gitDecoration.addedResourceForeground",
    "git-modified": "gitDecoration.modifiedResourceForeground",
    "git-untracked": "gitDecoration.untrackedResourceForeground",
    "info": "editorInfo.foreground",
    "link": "textLink.foreground",
    "code-block": "textCodeBlock.background",
    "quote-border": "textBlockQuote.border",
    "separator": "textSeparator.foreground",
}

# Terminal colour tags ({red|…}), in the palette's ANSI slot order.
ANSI_NAMES = (
    "black",
    "red",
    "green",
    "yellow",
    "blue",
    "magenta",
    "cyan",
    "white",
    "bright_black",
    "bright_red",
    "bright_green",
    "bright_yellow",
    "bright_blue",
    "bright_magenta",
    "bright_cyan",
    "bright_white",
)


def css_colours(palette: Palette) -> dict[str, str]:
    """CSS variable name → colour, for every colour the screenshot templates use."""
    workbench = color_theme(palette)["colors"]
    out = {name: palette.roles[role] for name, role in SYNTAX.items()}
    out |= {name: workbench[key] for name, key in WORKBENCH.items()}
    out |= {f"ansi-{name}": c for name, c in zip(ANSI_NAMES, palette.ansi, strict=True)}
    out["comment-style"] = palette.styles.get("syntax.comment", "normal")
    out["keyword-style"] = palette.styles.get("syntax.keyword", "normal")
    return out
