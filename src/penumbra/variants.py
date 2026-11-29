"""The variants page, palettes/README.md: every variant's code legend and colours."""

from collections.abc import Mapping

from penumbra.palette import Palette

HEADER = """\
<!-- Generated from the palette files in this folder by `just generate`; don't edit by hand. -->

# Variants

Every variant of Penumbra. The VS Code extension includes them all: choose one in the theme
picker (<kbd>Ctrl</kbd> <kbd>K</kbd> then <kbd>Ctrl</kbd> <kbd>T</kbd>, or <kbd>⌘</kbd> <kbd>K</kbd>
then <kbd>⌘</kbd> <kbd>T</kbd> on macOS).
"""


def variants_page(palettes: Mapping[str, Palette]) -> str:
    """palettes maps each palette file's slug to its palette."""
    sections = [HEADER]
    for slug, palette in palettes.items():
        rows = "\n".join(
            f'| <img src="../assets/palette/{slug}/{name}.png" width="20" alt=""> '
            f"| {name} | `{hex_value}` | {_roles_of(palette, hex_value)} |"
            for name, hex_value in palette.colours.items()
        )
        sections.append(
            f"## {palette.name}\n\n"
            f'<img src="../assets/legend/{slug}.svg" alt="{palette.name}: a highlighted code '
            'sample with each syntax colour labelled">\n\n'
            f"<details>\n<summary>All {len(palette.colours)} colours</summary>\n\n"
            "| | Colour | Hex | Roles |\n|:-:|:--|:--|:--|\n"
            f"{rows}\n\n</details>\n"
        )
    return "\n".join(sections)


def _roles_of(palette: Palette, hex_value: str) -> str:
    return ", ".join(f"`{role}`" for role, value in palette.roles.items() if value == hex_value)
