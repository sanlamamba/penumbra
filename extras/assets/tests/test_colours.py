from penumbra.palette import Palette

from colours import css_colours


def test_paints_the_editor_in_the_variant_background(palettes: dict[str, Palette]) -> None:
    light = palettes["penumbra-light"]

    colours = css_colours(light)

    assert colours["bg"] == light.roles["ui.background"]


def test_names_terminal_colours_in_ansi_slot_order(palettes: dict[str, Palette]) -> None:
    penumbra = palettes["penumbra"]

    colours = css_colours(penumbra)

    assert (colours["ansi-red"], colours["ansi-bright_white"]) == (
        penumbra.ansi[1],
        penumbra.ansi[15],
    )


def test_sets_comments_in_the_palette_style(palettes: dict[str, Palette]) -> None:
    colours = css_colours(palettes["penumbra"])

    assert colours["comment-style"] == "italic"


def test_sets_keywords_in_the_palette_style(palettes: dict[str, Palette]) -> None:
    colours = css_colours(palettes["penumbra"])

    assert colours["keyword-style"] == "italic"
