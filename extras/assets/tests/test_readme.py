import re
from pathlib import Path

from penumbra.palette import Palette

from variants.readme import variants_readme

REPO_ROOT = Path(__file__).parents[3]


def test_lists_the_default_variant_then_dark_then_light(palettes: dict[str, Palette]) -> None:
    page = variants_readme(palettes)

    assert re.findall(r"^## (.+)$", page, flags=re.MULTILINE) == [
        "Penumbra",
        "Penumbra Clear",
        "Penumbra Dusk",
        "Penumbra Midnight",
        "Penumbra Rose",
        "Penumbra Blush",
        "Penumbra Light",
        "Penumbra Paper",
    ]


def test_shows_each_variant_card(palettes: dict[str, Palette]) -> None:
    page = variants_readme(palettes)

    assert '<img src="../assets/variants/penumbra-light.png"' in page


def test_lists_each_colour_with_its_hex_and_roles(palettes: dict[str, Palette]) -> None:
    page = variants_readme(palettes)

    assert "| sky | `#80ACF8` | `ui.focus`, `syntax.function` |" in page


def test_committed_variants_page_is_current(palettes: dict[str, Palette]) -> None:
    committed = (REPO_ROOT / "palettes" / "README.md").read_text(encoding="utf-8")

    page = variants_readme(palettes)

    assert page == committed
