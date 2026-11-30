import re
from pathlib import Path

import pytest

from penumbra.palette import parse_palette
from penumbra.vscode import ColorTheme, TokenRule, color_theme

PALETTES = Path(__file__).parents[1] / "palettes"
PALETTE_TEXT = (PALETTES / "variants" / "penumbra.toml").read_text(encoding="utf-8")
FAMILY_TEXT = (PALETTES / "family.toml").read_text(encoding="utf-8")


def palette_text_with(old: str, new: str) -> str:
    assert old in PALETTE_TEXT
    return PALETTE_TEXT.replace(old, new, 1)


def rule_for(theme: ColorTheme, scope: str) -> TokenRule:
    [rule] = [rule for rule in theme["tokenColors"] if scope in rule["scope"].split(", ")]
    return rule


def test_uses_only_palette_colours_with_optional_alpha() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)
    palette_hexes = set(palette.roles.values()) | set(palette.ansi)

    theme = color_theme(palette)

    colours = re.findall(r"#\w+", repr(theme))
    assert [
        colour
        for colour in colours
        if not re.fullmatch(r"#[0-9A-F]{6}([0-9A-F]{2})?", colour)
        or colour[:7] not in palette_hexes
    ] == []


@pytest.mark.parametrize(
    ("key", "expected"),
    [
        ("editor.background", "#1D1D26"),
        ("editor.foreground", "#C1C3D0"),
        ("sideBar.background", "#15151E"),
        ("editor.selectionBackground", "#3B3B4F"),
        ("focusBorder", "#80ACF8"),
        ("gitDecoration.deletedResourceForeground", "#F37574"),
        ("editorWarning.foreground", "#EACB72"),
        ("button.hoverBackground", "#80ACF8CC"),
    ],
)
def test_maps_workbench_colours_to_roles(key: str, expected: str) -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert theme["colors"][key] == expected


def test_maps_terminal_colours_in_ansi_slot_order() -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert (theme["colors"]["terminal.ansiBlack"], theme["colors"]["terminal.ansiBrightBlack"]) == (
        "#31313F",
        "#838595",
    )


def test_takes_name_and_type_from_the_palette() -> None:
    text = palette_text_with('name = "Penumbra"', 'name = "Penumbra Light"')
    text = text.replace('appearance = "dark"', 'appearance = "light"', 1)

    theme = color_theme(parse_palette(text, FAMILY_TEXT))

    assert (theme["name"], theme["type"]) == ("Penumbra Light", "light")


@pytest.mark.parametrize(
    ("scope", "expected"),
    [
        ("comment", "#918CB8"),
        ("keyword", "#E28AD8"),
        ("keyword.operator", "#62CBD0"),
        ("entity.name.function", "#80ACF8"),
        ("entity.name.type", "#EACB72"),
        ("variable.parameter", "#F37574"),
        ("string", "#8CCB6A"),
        ("constant", "#F09C5B"),
    ],
)
def test_colours_syntax_scopes_by_role(scope: str, expected: str) -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert rule_for(theme, scope)["settings"]["foreground"] == expected


@pytest.mark.parametrize("scope", ["comment", "keyword"])
def test_italicises_comments_and_keywords(scope: str) -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert rule_for(theme, scope)["settings"]["fontStyle"] == "italic"


def test_takes_font_styles_from_the_palette() -> None:
    assert '"syntax.keyword" = "italic"\n' in FAMILY_TEXT
    family = FAMILY_TEXT.replace('"syntax.keyword" = "italic"\n', "", 1)

    theme = color_theme(parse_palette(PALETTE_TEXT, family))

    assert rule_for(theme, "keyword")["settings"]["fontStyle"] == ""


def test_enables_semantic_highlighting() -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert theme["semanticHighlighting"] is True


def test_colours_semantic_parameters_as_variables() -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert theme["semanticTokenColors"]["parameter"] == {"foreground": "#F37574"}


def test_italicises_semantic_keywords() -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert theme["semanticTokenColors"]["keyword"] == {"foreground": "#E28AD8", "italic": True}


def test_keeps_a_rule_s_own_font_style() -> None:
    theme = color_theme(parse_palette(PALETTE_TEXT, FAMILY_TEXT))

    assert rule_for(theme, "markup.bold")["settings"]["fontStyle"] == "bold"
