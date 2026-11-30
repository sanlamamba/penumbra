import json
from pathlib import Path

from penumbra.palette import Palette

from rendered import MANIFEST, fingerprint, official_pages
from variants import cards

REPO_ROOT = Path(__file__).parents[3]


def test_committed_images_match_the_palettes(palettes: dict[str, Palette]) -> None:
    committed = json.loads((REPO_ROOT / MANIFEST).read_text(encoding="utf-8"))

    current = {path: fingerprint(html) for path, html in official_pages(palettes).items()}

    assert committed == current


def test_tells_variants_apart(palettes: dict[str, Palette]) -> None:
    dark = fingerprint(cards.build(palettes["penumbra"]))

    light = fingerprint(cards.build(palettes["penumbra-light"]))

    assert dark != light
