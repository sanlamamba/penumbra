"""Parses one palette file and refuses it unless it meets every rule in docs/palette.md."""

import re
import tomllib
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Literal

from penumbra.legibility import check_legibility

type Appearance = Literal["dark", "light"]

ROLES = frozenset(
    {
        "ui.background",
        "ui.panel",
        "ui.line_highlight",
        "ui.border",
        "ui.selection",
        "ui.invisible",
        "ui.text_muted",
        "ui.text",
        "ui.text_bright",
        "ui.focus",
        "ui.link",
        "syntax.comment",
        "syntax.keyword",
        "syntax.operator",
        "syntax.function",
        "syntax.type",
        "syntax.variable",
        "syntax.string",
        "syntax.constant",
        "diff.added",
        "diff.deleted",
        "diff.modified",
        "diff.conflict",
        "status.error",
        "status.warning",
    }
)
STYLES = frozenset({"italic", "bold", "underline"})
ANSI_SLOTS = 16
HEX = re.compile(r"#[0-9A-F]{6}")


@dataclass(frozen=True)
class Palette:
    name: str
    appearance: Appearance
    colours: Mapping[str, str]
    roles: Mapping[str, str]
    styles: Mapping[str, str]
    ansi: tuple[str, ...]


def parse_palette(text: str) -> Palette:
    document = tomllib.loads(text)
    match document["appearance"]:
        case "dark" | "light" as appearance:
            pass
        case other:
            msg = f"appearance must be 'dark' or 'light', got {other!r}"
            raise ValueError(msg)

    colours: dict[str, str] = document["colors"]
    for colour, value in colours.items():
        if not HEX.fullmatch(value):
            msg = f"colour {colour!r} is not a #RRGGBB hex value: {value!r}"
            raise ValueError(msg)

    role_colours: dict[str, str] = {
        f"{group}.{key}": colour
        for group, table in document["roles"].items()
        for key, colour in table.items()
    }
    if missing := ROLES - role_colours.keys():
        msg = f"missing roles: {', '.join(sorted(missing))}"
        raise ValueError(msg)
    if unknown := role_colours.keys() - ROLES:
        msg = f"unknown roles: {', '.join(sorted(unknown))}"
        raise ValueError(msg)
    for role, colour in role_colours.items():
        if colour not in colours:
            msg = f"role {role!r} points at unknown colour {colour!r}"
            raise ValueError(msg)

    ansi_colours: list[str] = document["terminal"]["ansi"]
    if len(ansi_colours) != ANSI_SLOTS:
        msg = f"terminal.ansi needs {ANSI_SLOTS} colours, got {len(ansi_colours)}"
        raise ValueError(msg)
    for slot, colour in enumerate(ansi_colours):
        if colour not in colours:
            msg = f"terminal.ansi slot {slot} points at unknown colour {colour!r}"
            raise ValueError(msg)

    used = set(role_colours.values()) | set(ansi_colours)
    for colour in colours:
        if colour not in used:
            msg = f"colour {colour!r} is not used by any role or ANSI slot"
            raise ValueError(msg)

    styles: dict[str, str] = document["styles"]
    for role, style in styles.items():
        if role not in ROLES:
            msg = f"style for unknown role {role!r}"
            raise ValueError(msg)
        if style not in STYLES:
            msg = f"role {role!r} has unknown style {style!r}"
            raise ValueError(msg)

    check_legibility(colours, role_colours)
    return Palette(
        name=document["name"],
        appearance=appearance,
        colours=colours,
        roles={role: colours[colour] for role, colour in role_colours.items()},
        styles=styles,
        ansi=tuple(colours[colour] for colour in ansi_colours),
    )
