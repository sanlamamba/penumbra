from pathlib import Path

from penumbra_eclipse.palette import parse_palette

PALETTE_TEXT = (Path(__file__).parents[1] / "palettes" / "penumbra-eclipse.toml").read_text(
    encoding="utf-8"
)


def test_reads_name_and_appearance() -> None:
    palette = parse_palette(PALETTE_TEXT)

    assert (palette.name, palette.appearance) == ("Penumbra Eclipse", "dark")


def test_resolves_roles_to_hex() -> None:
    palette = parse_palette(PALETTE_TEXT)

    assert palette.roles["syntax.keyword"] == "#E28AD8"


def test_reads_styles() -> None:
    palette = parse_palette(PALETTE_TEXT)

    assert palette.styles == {"syntax.comment": "italic", "syntax.keyword": "italic"}


def test_resolves_ansi_slots_to_hex() -> None:
    palette = parse_palette(PALETTE_TEXT)

    assert (palette.ansi[0], palette.ansi[8], palette.ansi[15]) == ("#31313F", "#838595", "#E3E4EC")
