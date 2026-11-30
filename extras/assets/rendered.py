"""The images `just assets` keeps in the repo, and a record of what each was rendered from.

assets/rendered.json maps each image to a SHA-256 of its page's HTML, which holds the palette's
colours, the fonts, the code and the templates. Comparing it with the current HTML finds a stale
image without a browser; the PNG bytes themselves can differ slightly from machine to machine.
"""

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path

from penumbra.palette import Palette

import settings
from screenshots import window
from screenshots.scenes import SCREENSHOTS, Scene
from variants import cards

MANIFEST = Path("assets/rendered.json")


def screenshot_path(scene: Scene, slug: str) -> Path:
    """Where a screenshot goes: scene's "out", with the slug added for a non-default variant."""
    out = Path(scene["out"])
    if slug == settings.DEFAULT_VARIANT:
        return out
    return out.with_name(f"{out.stem}-{slug}{out.suffix}")


def card_path(slug: str) -> Path:
    return Path("assets/variants") / f"{slug}.png"


def official_pages(palettes: Mapping[str, Palette]) -> dict[str, str]:
    """The HTML of every image kept in the repo, by its path: the screenshots in the default
    variant and every variant's card."""
    default = palettes[settings.DEFAULT_VARIANT]
    pages = {
        str(screenshot_path(scene, settings.DEFAULT_VARIANT)): window.build(
            scene, default, *settings.SCREENSHOT_SIZE
        )
        for scene in SCREENSHOTS
    }
    pages |= {str(card_path(slug)): cards.build(palette) for slug, palette in palettes.items()}
    return pages


def fingerprint(html: str) -> str:
    return hashlib.sha256(html.encode()).hexdigest()


def record(root: Path, pages: Mapping[Path, str]) -> None:
    """Write the fingerprints of the images just rendered into the manifest, keeping the rest."""
    manifest_path = root / MANIFEST
    manifest = (
        json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
    )
    manifest |= {str(path): fingerprint(html) for path, html in pages.items()}
    manifest_path.write_text(
        json.dumps(dict(sorted(manifest.items())), indent=2) + "\n", encoding="utf-8"
    )
