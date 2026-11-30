import shutil
from pathlib import Path

import pytest

from penumbra.generate import outputs, stale_outputs, write_outputs

REPO_ROOT = Path(__file__).parents[1]
THEME = Path("vscode/themes/penumbra-color-theme.json")
LICENSE = Path("vscode/LICENSE")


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

    assert sorted(stale) == [LICENSE, THEME]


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


def test_ships_the_repository_licence_with_the_extension(project: Path) -> None:
    licence = outputs(project)[LICENSE]

    assert licence == b"MIT License\n"
