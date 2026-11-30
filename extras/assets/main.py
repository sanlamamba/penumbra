"""Renders the screenshots and variant cards from the palettes in palettes/: `just assets`."""

import argparse
import sys
from pathlib import Path

from penumbra.palette import load_palettes

import settings
from render import Renderer
from rendered import card_path, record, screenshot_path
from screenshots import scenes, window
from variants import cards
from variants.readme import variants_readme

TARGETS = ("screenshots", "variants")
# --keep-html writes here, inside this tool's folder, never into the repo's assets/.
HTML_DIR = Path(__file__).parent / "build"


def main() -> None:
    root = Path.cwd()
    palettes = load_palettes(root / "palettes")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "targets",
        nargs="*",
        choices=TARGETS,
        help="screenshots: assets/vscode-*.png; variants: assets/variants/ and palettes/README.md "
        "(default: both)",
    )
    parser.add_argument(
        "--variant",
        choices=[*palettes, "all"],
        default=settings.DEFAULT_VARIANT,
        help=f"screenshots' variant (default {settings.DEFAULT_VARIANT}); "
        "others are saved as <name>-<slug>.png",
    )
    parser.add_argument(
        "--only",
        action="append",
        choices=[scene["name"] for scene in scenes.SCREENSHOTS],
        help="render only this screenshot (repeatable)",
    )
    parser.add_argument(
        "--scale", type=float, default=1, help="screenshots' pixel density (2: 2560 by 1600)"
    )
    parser.add_argument(
        "--keep-html", action="store_true", help="also save each page's HTML in build/"
    )
    args = parser.parse_args()
    targets = args.targets or TARGETS

    kept: dict[Path, str] = {}

    def write(
        renderer: Renderer, html: str, out: Path, size: tuple[int, int], scale: float
    ) -> None:
        if args.keep_html:
            HTML_DIR.mkdir(exist_ok=True)
            (HTML_DIR / f"{out.stem}.html").write_text(html, encoding="utf-8")
        renderer.html_to_png(html, root / out, *size, scale)
        sys.stdout.write(f"{out}\n")

    with Renderer() as renderer:
        if "screenshots" in targets:
            slugs = list(palettes) if args.variant == "all" else [args.variant]
            chosen = [s for s in scenes.SCREENSHOTS if not args.only or s["name"] in args.only]
            for slug in slugs:
                for scene in chosen:
                    out = screenshot_path(scene, slug)
                    html = window.build(scene, palettes[slug], *settings.SCREENSHOT_SIZE)
                    write(renderer, html, out, settings.SCREENSHOT_SIZE, args.scale)
                    if slug == settings.DEFAULT_VARIANT:
                        kept[out] = html
        if "variants" in targets:
            for slug, palette in palettes.items():
                html = cards.build(palette)
                write(renderer, html, card_path(slug), settings.CARD_SIZE, settings.CARD_SCALE)
                kept[card_path(slug)] = html
            readme = root / "palettes" / "README.md"
            readme.write_text(variants_readme(palettes), encoding="utf-8")
            sys.stdout.write(f"{readme.relative_to(root)}\n")
    record(root, kept)


if __name__ == "__main__":
    main()
