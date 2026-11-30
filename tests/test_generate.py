import json
import shutil
import struct
from pathlib import Path

import pytest

from penumbra.generate import outputs, stale_outputs, write_outputs
from penumbra.palette import load_palettes

REPO_ROOT = Path(__file__).parents[1]
THEME = Path("vscode/themes/penumbra-color-theme.json")
ICON = Path("vscode/icon.png")
LICENSE = Path("vscode/LICENSE")
SKY_SWATCH = Path("assets/palette/penumbra/sky.png")
LEGEND = Path("assets/legend/penumbra.svg")
VARIANTS = Path("palettes/README.md")


@pytest.fixture
def project(tmp_path: Path) -> Path:
    (tmp_path / "palettes" / "variants").mkdir(parents=True)
    shutil.copy(REPO_ROOT / "palettes" / "family.toml", tmp_path / "palettes")
    shutil.copy(
        REPO_ROOT / "palettes" / "variants" / "penumbra.toml", tmp_path / "palettes" / "variants"
    )
    (tmp_path / "LICENSE").write_text("MIT License\n", encoding="utf-8")
    return tmp_path


def test_lists_every_output_as_stale_before_generating(project: Path) -> None:
    stale = stale_outputs(project)

    assert (
        set(stale) == set(outputs(project)) >= {LICENSE, ICON, THEME, SKY_SWATCH, LEGEND, VARIANTS}
    )


def test_lists_nothing_as_stale_after_generating(project: Path) -> None:
    write_outputs(project)

    assert stale_outputs(project) == []


def test_lists_a_changed_output_as_stale(project: Path) -> None:
    write_outputs(project)
    theme = project / THEME
    theme.write_bytes(theme.read_bytes().replace(b"#1D1D26", b"#1D1D27", 1))

    stale = stale_outputs(project)

    assert stale == [THEME]


def test_generates_a_vscode_theme_per_palette_file(project: Path) -> None:
    light = (project / "palettes" / "variants" / "penumbra.toml").read_text(encoding="utf-8")
    (project / "palettes" / "variants" / "penumbra-light.toml").write_text(
        light.replace('appearance = "dark"', 'appearance = "light"', 1), encoding="utf-8"
    )

    generated = outputs(project)

    assert Path("vscode/themes/penumbra-light-color-theme.json") in generated


def test_generates_a_swatch_per_colour_per_palette_file(project: Path) -> None:
    generated = outputs(project)

    swatches = sorted(path.stem for path in generated if path.parent == SKY_SWATCH.parent)
    colours = sorted(load_palettes(project / "palettes")["penumbra"].colours)
    assert swatches == colours


def test_lists_every_palette_file_on_the_variants_page(project: Path) -> None:
    light = (project / "palettes" / "variants" / "penumbra.toml").read_text(encoding="utf-8")
    (project / "palettes" / "variants" / "penumbra-light.toml").write_text(
        light.replace('name = "Penumbra"', 'name = "Penumbra Light"', 1), encoding="utf-8"
    )

    page = outputs(project)[VARIANTS].decode()

    assert "## Penumbra\n" in page
    assert "## Penumbra Light\n" in page
    assert "../assets/legend/penumbra-light.svg" in page
    assert "`#80ACF8`" in page


def test_ships_the_repository_licence_with_the_extension(project: Path) -> None:
    licence = outputs(project)[LICENSE]

    assert licence == b"MIT License\n"


def test_committed_outputs_are_current() -> None:
    stale = stale_outputs(REPO_ROOT)

    assert stale == []


def test_icon_is_a_256_by_256_png(project: Path) -> None:
    icon = outputs(project)[ICON]

    assert (icon[:8], struct.unpack(">II", icon[16:24])) == (b"\x89PNG\r\n\x1a\n", (256, 256))


def test_extension_lists_one_theme_per_palette_file() -> None:
    palettes = load_palettes(REPO_ROOT / "palettes")

    manifest = json.loads((REPO_ROOT / "vscode" / "package.json").read_text(encoding="utf-8"))

    assert manifest["contributes"]["themes"] == [
        {
            "label": palette.name,
            "uiTheme": {"dark": "vs-dark", "light": "vs"}[palette.appearance],
            "path": f"./themes/{slug}-color-theme.json",
        }
        for slug, palette in palettes.items()
    ]
