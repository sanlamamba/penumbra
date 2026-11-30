from pathlib import Path

from penumbra.palette import parse_palette

PALETTES = Path(__file__).parents[1] / "palettes"
PALETTE_TEXT = (PALETTES / "variants" / "penumbra.toml").read_text(encoding="utf-8")
FAMILY_TEXT = (PALETTES / "family.toml").read_text(encoding="utf-8")


def test_reads_name_and_appearance() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)

    assert (palette.name, palette.appearance) == ("Penumbra", "dark")


def test_resolves_roles_to_hex() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)

    assert palette.roles["syntax.keyword"] == "#E28AD8"


def test_reads_styles() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)

    assert palette.styles == {"syntax.comment": "italic", "syntax.keyword": "italic"}


def test_resolves_ansi_slots_to_hex() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)

    assert (palette.ansi[0], palette.ansi[8], palette.ansi[15]) == ("#31313F", "#838595", "#E3E4EC")


def test_resolves_colours_by_name_to_hex() -> None:
    palette = parse_palette(PALETTE_TEXT, FAMILY_TEXT)

    assert (palette.colours["umbra"], palette.colours["sky"]) == ("#15151E", "#80ACF8")


def test_a_variant_role_overrides_the_family_role() -> None:
    text = PALETTE_TEXT + '\n[roles.diff]\nadded = "sky"\n'

    palette = parse_palette(text, FAMILY_TEXT)

    assert palette.roles["diff.added"] == "#80ACF8"
