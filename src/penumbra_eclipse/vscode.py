"""The VS Code colour theme: workbench colours, TextMate token rules and semantic token colours."""

from typing import NotRequired, TypedDict

from penumbra_eclipse.palette import Appearance, Palette


class TokenSettings(TypedDict):
    foreground: str
    fontStyle: str


class TokenRule(TypedDict):
    name: str
    scope: str
    settings: TokenSettings


class SemanticTokenStyle(TypedDict):
    foreground: str
    italic: NotRequired[bool]


class ColorTheme(TypedDict):
    name: str
    type: Appearance
    semanticHighlighting: bool
    colors: dict[str, str]
    tokenColors: list[TokenRule]
    semanticTokenColors: dict[str, SemanticTokenStyle]


# VS Code key -> role, or "role@alpha" for the role's hex plus a two-digit alpha.
WORKBENCH_COLOURS = {
    "foreground": "ui.text",
    "descriptionForeground": "ui.text_muted",
    "disabledForeground": "ui.invisible",
    "errorForeground": "status.error",
    "focusBorder": "ui.focus",
    "selection.background": "ui.selection",
    "icon.foreground": "ui.text",
    "widget.border": "ui.border",
    "widget.shadow": "ui.panel@80",
    "sash.hoverBorder": "ui.focus",
    "textLink.foreground": "ui.link",
    "textLink.activeForeground": "ui.link",
    "textPreformat.foreground": "ui.text_bright",
    "textBlockQuote.background": "ui.line_highlight",
    "textBlockQuote.border": "ui.border",
    "textCodeBlock.background": "ui.panel",
    "textSeparator.foreground": "ui.border",
    "button.background": "ui.focus",
    "button.foreground": "ui.background",
    "button.hoverBackground": "ui.focus@CC",
    "button.secondaryBackground": "ui.selection",
    "button.secondaryForeground": "ui.text",
    "button.secondaryHoverBackground": "ui.border",
    "badge.background": "ui.focus",
    "badge.foreground": "ui.background",
    "progressBar.background": "ui.focus",
    "input.background": "ui.panel",
    "input.border": "ui.border",
    "input.foreground": "ui.text",
    "input.placeholderForeground": "ui.text_muted",
    "inputOption.activeBorder": "ui.focus",
    "inputOption.activeBackground": "ui.focus@33",
    "inputValidation.errorBorder": "status.error",
    "inputValidation.warningBorder": "status.warning",
    "inputValidation.infoBorder": "ui.focus",
    "inputValidation.errorBackground": "ui.panel",
    "inputValidation.warningBackground": "ui.panel",
    "inputValidation.infoBackground": "ui.panel",
    "dropdown.background": "ui.panel",
    "dropdown.listBackground": "ui.panel",
    "dropdown.border": "ui.border",
    "dropdown.foreground": "ui.text",
    "checkbox.background": "ui.panel",
    "checkbox.border": "ui.border",
    "checkbox.foreground": "ui.text",
    "scrollbar.shadow": "ui.panel",
    "scrollbarSlider.background": "ui.selection@80",
    "scrollbarSlider.hoverBackground": "ui.selection",
    "scrollbarSlider.activeBackground": "ui.text_muted@80",
    "list.activeSelectionBackground": "ui.selection",
    "list.activeSelectionForeground": "ui.text_bright",
    "list.inactiveSelectionBackground": "ui.line_highlight",
    "list.hoverBackground": "ui.line_highlight",
    "list.focusOutline": "ui.focus",
    "list.highlightForeground": "ui.focus",
    "list.errorForeground": "status.error",
    "list.warningForeground": "status.warning",
    "list.dropBackground": "ui.selection",
    "tree.indentGuidesStroke": "ui.border",
    "activityBar.background": "ui.panel",
    "activityBar.foreground": "ui.text_bright",
    "activityBar.inactiveForeground": "ui.text_muted",
    "activityBar.border": "ui.border",
    "activityBar.activeBorder": "ui.focus",
    "activityBarBadge.background": "ui.focus",
    "activityBarBadge.foreground": "ui.background",
    "sideBar.background": "ui.panel",
    "sideBar.foreground": "ui.text",
    "sideBar.border": "ui.border",
    "sideBarTitle.foreground": "ui.text_bright",
    "sideBarSectionHeader.background": "ui.panel",
    "sideBarSectionHeader.foreground": "ui.text_bright",
    "sideBarSectionHeader.border": "ui.border",
    "editorGroup.border": "ui.border",
    "editorGroupHeader.tabsBackground": "ui.panel",
    "editorGroupHeader.tabsBorder": "ui.border",
    "tab.activeBackground": "ui.background",
    "tab.activeForeground": "ui.text_bright",
    "tab.activeBorderTop": "ui.focus",
    "tab.inactiveBackground": "ui.panel",
    "tab.inactiveForeground": "ui.text_muted",
    "tab.border": "ui.border",
    "tab.hoverBackground": "ui.line_highlight",
    "tab.unfocusedActiveForeground": "ui.text",
    "tab.activeModifiedBorder": "diff.modified",
    "breadcrumb.foreground": "ui.text_muted",
    "breadcrumb.focusForeground": "ui.text_bright",
    "breadcrumb.activeSelectionForeground": "ui.text_bright",
    "breadcrumbPicker.background": "ui.panel",
    "editor.background": "ui.background",
    "editor.foreground": "ui.text",
    "editorCursor.foreground": "ui.text_bright",
    "editor.lineHighlightBackground": "ui.line_highlight",
    "editor.lineHighlightBorder": "ui.line_highlight",
    "editor.selectionBackground": "ui.selection",
    "editor.inactiveSelectionBackground": "ui.selection@99",
    "editor.selectionHighlightBackground": "ui.focus@26",
    "editor.wordHighlightBackground": "ui.focus@26",
    "editor.wordHighlightStrongBackground": "ui.focus@40",
    "editor.findMatchBackground": "status.warning@66",
    "editor.findMatchHighlightBackground": "status.warning@33",
    "editor.findRangeHighlightBackground": "ui.line_highlight",
    "editor.hoverHighlightBackground": "ui.focus@26",
    "editor.rangeHighlightBackground": "ui.line_highlight",
    "editorLineNumber.foreground": "ui.text_muted",
    "editorLineNumber.activeForeground": "ui.text_bright",
    "editorWhitespace.foreground": "ui.invisible",
    "editorIndentGuide.background1": "ui.border",
    "editorIndentGuide.activeBackground1": "ui.text_muted",
    "editorRuler.foreground": "ui.border",
    "editorBracketMatch.background": "ui.selection",
    "editorBracketMatch.border": "ui.text_muted",
    "editorBracketHighlight.foreground1": "ui.text_muted",
    "editorBracketHighlight.foreground2": "ui.text_muted",
    "editorBracketHighlight.foreground3": "ui.text_muted",
    "editorBracketHighlight.foreground4": "ui.text_muted",
    "editorBracketHighlight.foreground5": "ui.text_muted",
    "editorBracketHighlight.foreground6": "ui.text_muted",
    "editorBracketHighlight.unexpectedBracket.foreground": "status.error",
    "editorLink.activeForeground": "ui.link",
    "editorCodeLens.foreground": "ui.text_muted",
    "editorInlayHint.foreground": "ui.text_muted",
    "editorInlayHint.background": "ui.line_highlight",
    "editorError.foreground": "status.error",
    "editorWarning.foreground": "status.warning",
    "editorInfo.foreground": "ui.focus",
    "editorStickyScroll.background": "ui.background",
    "editorStickyScrollHover.background": "ui.line_highlight",
    "editorGutter.background": "ui.background",
    "editorGutter.addedBackground": "diff.added",
    "editorGutter.modifiedBackground": "diff.modified",
    "editorGutter.deletedBackground": "diff.deleted",
    "editorOverviewRuler.border": "ui.border",
    "editorOverviewRuler.errorForeground": "status.error",
    "editorOverviewRuler.warningForeground": "status.warning",
    "editorOverviewRuler.addedForeground": "diff.added",
    "editorOverviewRuler.modifiedForeground": "diff.modified",
    "editorOverviewRuler.deletedForeground": "diff.deleted",
    "minimap.background": "ui.background",
    "minimap.selectionHighlight": "ui.selection",
    "minimap.findMatchHighlight": "status.warning",
    "minimap.errorHighlight": "status.error",
    "minimap.warningHighlight": "status.warning",
    "minimapGutter.addedBackground": "diff.added",
    "minimapGutter.modifiedBackground": "diff.modified",
    "minimapGutter.deletedBackground": "diff.deleted",
    "editorWidget.background": "ui.panel",
    "editorWidget.border": "ui.border",
    "editorSuggestWidget.background": "ui.panel",
    "editorSuggestWidget.border": "ui.border",
    "editorSuggestWidget.selectedBackground": "ui.selection",
    "editorSuggestWidget.highlightForeground": "ui.focus",
    "editorHoverWidget.background": "ui.panel",
    "editorHoverWidget.border": "ui.border",
    "peekView.border": "ui.focus",
    "peekViewEditor.background": "ui.panel",
    "peekViewResult.background": "ui.panel",
    "peekViewTitle.background": "ui.panel",
    "peekViewResult.selectionBackground": "ui.selection",
    "peekViewEditor.matchHighlightBackground": "status.warning@33",
    "peekViewResult.matchHighlightBackground": "status.warning@33",
    "diffEditor.insertedTextBackground": "diff.added@26",
    "diffEditor.removedTextBackground": "diff.deleted@26",
    "diffEditor.insertedLineBackground": "diff.added@14",
    "diffEditor.removedLineBackground": "diff.deleted@14",
    "diffEditor.border": "ui.border",
    "panel.background": "ui.background",
    "panel.border": "ui.border",
    "panelTitle.activeForeground": "ui.text_bright",
    "panelTitle.inactiveForeground": "ui.text_muted",
    "panelTitle.activeBorder": "ui.focus",
    "statusBar.background": "ui.panel",
    "statusBar.foreground": "ui.text_muted",
    "statusBar.border": "ui.border",
    "statusBar.debuggingBackground": "ui.selection",
    "statusBar.debuggingForeground": "ui.text_bright",
    "statusBar.noFolderBackground": "ui.panel",
    "statusBarItem.remoteBackground": "ui.focus",
    "statusBarItem.remoteForeground": "ui.background",
    "statusBarItem.hoverBackground": "ui.line_highlight",
    "titleBar.activeBackground": "ui.panel",
    "titleBar.inactiveBackground": "ui.panel",
    "titleBar.activeForeground": "ui.text",
    "titleBar.inactiveForeground": "ui.text_muted",
    "titleBar.border": "ui.border",
    "menu.background": "ui.panel",
    "menu.foreground": "ui.text",
    "menu.selectionBackground": "ui.selection",
    "menu.selectionForeground": "ui.text_bright",
    "menu.separatorBackground": "ui.border",
    "menu.border": "ui.border",
    "commandCenter.background": "ui.background",
    "commandCenter.border": "ui.border",
    "commandCenter.foreground": "ui.text",
    "quickInput.background": "ui.panel",
    "quickInput.foreground": "ui.text",
    "quickInputList.focusBackground": "ui.selection",
    "pickerGroup.foreground": "ui.focus",
    "pickerGroup.border": "ui.border",
    "notifications.background": "ui.panel",
    "notifications.foreground": "ui.text",
    "notifications.border": "ui.border",
    "notificationCenterHeader.background": "ui.panel",
    "notificationToast.border": "ui.border",
    "notificationsErrorIcon.foreground": "status.error",
    "notificationsWarningIcon.foreground": "status.warning",
    "notificationsInfoIcon.foreground": "ui.focus",
    "terminal.background": "ui.background",
    "terminal.foreground": "ui.text",
    "terminalCursor.foreground": "ui.text_bright",
    "terminal.selectionBackground": "ui.selection",
    "gitDecoration.addedResourceForeground": "diff.added",
    "gitDecoration.untrackedResourceForeground": "diff.added",
    "gitDecoration.modifiedResourceForeground": "diff.modified",
    "gitDecoration.deletedResourceForeground": "diff.deleted",
    "gitDecoration.conflictingResourceForeground": "diff.conflict",
    "gitDecoration.ignoredResourceForeground": "ui.text_muted",
    "debugToolBar.background": "ui.panel",
    "settings.headerForeground": "ui.text_bright",
    "settings.modifiedItemIndicator": "diff.modified",
    "keybindingLabel.background": "ui.line_highlight",
    "keybindingLabel.foreground": "ui.text",
    "keybindingLabel.border": "ui.border",
    "keybindingLabel.bottomBorder": "ui.border",
}

# In ANSI slot order 0-15.
TERMINAL_ANSI_KEYS = (
    "terminal.ansiBlack",
    "terminal.ansiRed",
    "terminal.ansiGreen",
    "terminal.ansiYellow",
    "terminal.ansiBlue",
    "terminal.ansiMagenta",
    "terminal.ansiCyan",
    "terminal.ansiWhite",
    "terminal.ansiBrightBlack",
    "terminal.ansiBrightRed",
    "terminal.ansiBrightGreen",
    "terminal.ansiBrightYellow",
    "terminal.ansiBrightBlue",
    "terminal.ansiBrightMagenta",
    "terminal.ansiBrightCyan",
    "terminal.ansiBrightWhite",
)

# (name, scopes, role, font style); None takes the role's style from the palette.
TOKEN_RULES: tuple[tuple[str, tuple[str, ...], str, str | None], ...] = (
    ("Comments", ("comment", "punctuation.definition.comment"), "syntax.comment", None),
    ("Keywords", ("keyword", "storage.type", "storage.modifier"), "syntax.keyword", None),
    (
        "Word operators",
        (
            "keyword.operator.logical.python",
            "keyword.operator.word",
            "keyword.operator.new",
            "keyword.operator.expression",
            "keyword.operator.wordlike",
            "keyword.operator.instanceof",
        ),
        "syntax.keyword",
        None,
    ),
    ("Operators", ("keyword.operator", "punctuation.separator.key-value"), "syntax.operator", None),
    (
        "Escapes and regular expressions",
        (
            "constant.character.escape",
            "string.regexp",
            "constant.other.placeholder",
            "punctuation.definition.template-expression",
        ),
        "syntax.operator",
        None,
    ),
    (
        "Functions",
        (
            "entity.name.function",
            "support.function",
            "variable.function",
            "meta.function-call.generic",
            "meta.decorator",
        ),
        "syntax.function",
        None,
    ),
    (
        "Types",
        (
            "entity.name.type",
            "entity.name.class",
            "entity.name.namespace",
            "support.type",
            "support.class",
            "entity.other.inherited-class",
            "storage.type.primitive",
        ),
        "syntax.type",
        None,
    ),
    ("Plain variables", ("variable", "support.variable"), "ui.text", None),
    (
        "Members and parameters",
        (
            "variable.parameter",
            "variable.other.member",
            "variable.other.property",
            "variable.other.object.property",
            "variable.language",
            "support.variable.property",
        ),
        "syntax.variable",
        None,
    ),
    (
        "Tags and keys",
        (
            "entity.name.tag",
            "support.type.property-name",
            "meta.mapping.key string",
            "meta.object-literal.key",
            "punctuation.definition.list.begin.markdown",
        ),
        "syntax.variable",
        None,
    ),
    (
        "Strings",
        ("string", "constant.other.symbol", "markup.inline.raw", "markup.raw"),
        "syntax.string",
        None,
    ),
    (
        "Constants",
        (
            "constant",
            "support.constant",
            "variable.other.constant",
            "variable.other.enummember",
            "entity.other.attribute-name",
        ),
        "syntax.constant",
        None,
    ),
    (
        "Headings",
        ("markup.heading", "entity.name.section", "meta.diff.header", "meta.diff.range"),
        "syntax.function",
        "bold",
    ),
    ("Bold", ("markup.bold",), "syntax.type", "bold"),
    ("Italic", ("markup.italic",), "syntax.keyword", "italic"),
    ("Quotes", ("markup.quote",), "syntax.comment", None),
    ("Links", ("markup.underline.link", "string.other.link", "meta.link"), "ui.link", None),
    ("Inserted", ("markup.inserted",), "diff.added", None),
    ("Deleted", ("markup.deleted",), "diff.deleted", None),
    ("Changed", ("markup.changed",), "diff.modified", None),
    ("Invalid", ("invalid",), "status.error", "underline"),
)

# Role -> VS Code's standard semantic token types.
SEMANTIC_TOKENS = {
    "syntax.type": ("namespace", "class", "enum", "interface", "struct", "type", "typeParameter"),
    "syntax.function": ("function", "method", "macro", "decorator"),
    "syntax.variable": ("parameter", "property"),
    "syntax.constant": ("enumMember", "number"),
    "ui.text": ("variable",),
    "syntax.keyword": ("keyword",),
    "syntax.string": ("string",),
    "syntax.operator": ("regexp", "operator"),
    "syntax.comment": ("comment",),
}


def color_theme(palette: Palette) -> ColorTheme:
    return {
        "name": palette.name,
        "type": palette.appearance,
        "semanticHighlighting": True,
        "colors": {key: _colour(palette, role) for key, role in WORKBENCH_COLOURS.items()}
        | dict(zip(TERMINAL_ANSI_KEYS, palette.ansi, strict=True)),
        "tokenColors": [
            {
                "name": name,
                "scope": ", ".join(scopes),
                "settings": {
                    "foreground": palette.roles[role],
                    "fontStyle": palette.styles.get(role, "") if style is None else style,
                },
            }
            for name, scopes, role, style in TOKEN_RULES
        ],
        "semanticTokenColors": {
            token: _semantic_style(palette, role)
            for role, tokens in SEMANTIC_TOKENS.items()
            for token in tokens
        },
    }


def _colour(palette: Palette, role_with_alpha: str) -> str:
    role, _, alpha = role_with_alpha.partition("@")
    return palette.roles[role] + alpha


def _semantic_style(palette: Palette, role: str) -> SemanticTokenStyle:
    if palette.styles.get(role) == "italic":
        return {"foreground": palette.roles[role], "italic": True}
    return {"foreground": palette.roles[role]}
