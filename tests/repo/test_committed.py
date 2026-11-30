"""Checks that the committed files agree with the palettes; `just mutate` skips tests/repo/."""

import json
from pathlib import Path

from penumbra.generate import stale_outputs
from penumbra.palette import load_palettes

REPO_ROOT = Path(__file__).parents[2]


def test_committed_outputs_are_current() -> None:
    stale = stale_outputs(REPO_ROOT)

    assert stale == []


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
