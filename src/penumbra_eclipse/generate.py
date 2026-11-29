"""Writes every generated file from the palettes in palettes/: `just generate`."""

import argparse
import json
import sys
from pathlib import Path

from penumbra_eclipse.icon import icon_png
from penumbra_eclipse.palette import parse_palette
from penumbra_eclipse.vscode import color_theme

ICON_PALETTE = "penumbra-eclipse"


def outputs(root: Path) -> dict[Path, bytes]:
    """Every generated file, as a path relative to root mapped to its content."""
    palettes = {
        path.stem: parse_palette(path.read_text(encoding="utf-8"))
        for path in sorted((root / "palettes").glob("*.toml"))
    }
    files = {
        Path("vscode/themes") / f"{slug}-color-theme.json": (
            json.dumps(color_theme(palette), indent=2) + "\n"
        ).encode()
        for slug, palette in palettes.items()
    }
    files[Path("vscode/icon.png")] = icon_png(palettes[ICON_PALETTE])
    files[Path("vscode/LICENSE")] = (root / "LICENSE").read_bytes()
    return files


def write_outputs(root: Path) -> list[Path]:
    written = []
    for path, content in outputs(root).items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(content)
        written.append(path)
    return written


def stale_outputs(root: Path) -> list[Path]:
    """The outputs whose file is missing or differs from what the palettes generate."""
    return [
        path
        for path, content in outputs(root).items()
        if not (root / path).is_file() or (root / path).read_bytes() != content
    ]


def main() -> None:
    argparse.ArgumentParser(description=__doc__).parse_args()
    for path in write_outputs(Path.cwd()):
        sys.stdout.write(f"{path}\n")


if __name__ == "__main__":
    main()
