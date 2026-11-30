"""The variants page, palettes/README.md: every variant's card and colours."""

from collections.abc import Mapping

from penumbra.palette import Palette

from settings import DEFAULT_VARIANT

HEADER = """\
<!-- Generated from the palette files in this folder by `just assets`; don't edit by hand. -->

# Variants

Every variant of Penumbra. The VS Code extension includes them all: choose one in the theme
picker (<kbd>Ctrl</kbd> <kbd>K</kbd> then <kbd>Ctrl</kbd> <kbd>T</kbd>, or <kbd>⌘</kbd> <kbd>K</kbd>
then <kbd>⌘</kbd> <kbd>T</kbd> on macOS).
"""


def variants_readme(palettes: Mapping[str, Palette]) -> str:
    """palettes maps each slug to its variant; the default comes first, then dark, then light."""
    order = sorted(
        palettes,
        key=lambda slug: (slug != DEFAULT_VARIANT, palettes[slug].appearance != "dark", slug),
    )
    sections = [HEADER]
    for slug in order:
        palette = palettes[slug]
        rows = "\n".join(
            f"| {name} | `{hex_value}` | {_roles_of(palette, hex_value)} |"
            for name, hex_value in palette.colours.items()
        )
        sections.append(
            f"## {palette.name}\n\n"
            f'<img src="../assets/variants/{slug}.png" alt="{palette.name}: a highlighted code '
            'sample, what each colour means and the whole palette">\n\n'
            f"<details>\n<summary>All {len(palette.colours)} colours</summary>\n\n"
            "| Colour | Hex | Roles |\n|:--|:--|:--|\n"
            f"{rows}\n\n</details>\n"
        )
    return "\n".join(sections)


def _roles_of(palette: Palette, hex_value: str) -> str:
    return ", ".join(f"`{role}`" for role, value in palette.roles.items() if value == hex_value)
