"""The legibility rules every theme variant meets, measured against its own surfaces."""

import itertools
from collections.abc import Mapping

from penumbra.colour import DEFICIENCIES, contrast_ratio, delta_e, simulate

MIN_CONTRAST = {"ui.text": 9, "syntax.comment": 5}
MIN_SYNTAX_CONTRAST = 6
# Colours read as text: line numbers, git file names, errors, links.
SIGNAL_ROLES = (
    "diff.added",
    "diff.conflict",
    "diff.deleted",
    "diff.modified",
    "status.error",
    "status.warning",
    "ui.link",
    "ui.text_muted",
)
MIN_SIGNAL_CONTRAST = 4.5
MIN_TEXT_ON_LINE = 7
MIN_SYNTAX_ON_LINE = 4.5
MIN_TEXT_ON_SELECTION = 4.5
MIN_DELTA_E = 10
NEVER_CONFUSED = (("diff.added", "diff.deleted"), ("status.error", "status.warning"))
MIN_PAIR_DELTA_E = 15
MIN_SIMULATED_SYNTAX_DELTA_E = 6


def check_legibility(colours: Mapping[str, str], role_colours: Mapping[str, str]) -> None:
    """Raise ValueError unless every contrast and distance rule in docs/palette.md holds.

    colours maps colour name to hex; role_colours maps every role to a colour name.
    """
    hexes = {role: colours[name] for role, name in role_colours.items()}
    syntax_roles = sorted(role for role in hexes if role.startswith("syntax."))
    _check_contrast(
        hexes,
        {role: MIN_CONTRAST.get(role, MIN_SYNTAX_CONTRAST) for role in [*syntax_roles, "ui.text"]},
        "ui.background",
    )
    _check_contrast(hexes, dict.fromkeys(SIGNAL_ROLES, MIN_SIGNAL_CONTRAST), "ui.background")
    _check_contrast(hexes, {"ui.text": MIN_TEXT_ON_LINE}, "ui.line_highlight")
    _check_contrast(hexes, dict.fromkeys(syntax_roles, MIN_SYNTAX_ON_LINE), "ui.line_highlight")
    _check_contrast(hexes, {"ui.text": MIN_TEXT_ON_SELECTION}, "ui.selection")
    _check_distances(colours, role_colours, MIN_DELTA_E, "")


def check_colour_blind_safety(colours: Mapping[str, str], role_colours: Mapping[str, str]) -> None:
    """Raise ValueError unless the distance rules hold under every simulated deficiency."""
    for deficiency in DEFICIENCIES:
        seen = {name: simulate(value, deficiency) for name, value in colours.items()}
        _check_distances(seen, role_colours, MIN_SIMULATED_SYNTAX_DELTA_E, f"under {deficiency}, ")


def _check_contrast(hexes: Mapping[str, str], minimums: Mapping[str, float], surface: str) -> None:
    on = "" if surface == "ui.background" else f" on {surface}"
    for role, minimum in minimums.items():
        ratio = contrast_ratio(hexes[role], hexes[surface])
        if ratio < minimum:
            msg = f"role {role!r} contrast {ratio:.2f}:1{on} is below {minimum:g}:1"
            raise ValueError(msg)


def _check_distances(
    colours: Mapping[str, str], role_colours: Mapping[str, str], min_syntax: float, prefix: str
) -> None:
    syntax_colours = sorted(
        {name for role, name in role_colours.items() if role.startswith("syntax.")}
    )
    for first, second in itertools.combinations(syntax_colours, 2):
        distance = delta_e(colours[first], colours[second])
        if distance < min_syntax:
            msg = (
                f"{prefix}syntax colours {first!r} and {second!r} are only ΔE {distance:.1f} "
                f"apart, below {min_syntax:g}"
            )
            raise ValueError(msg)
    for first, second in NEVER_CONFUSED:
        distance = delta_e(colours[role_colours[first]], colours[role_colours[second]])
        if distance < MIN_PAIR_DELTA_E:
            msg = (
                f"{prefix}{first!r} and {second!r} are only ΔE {distance:.1f} apart, "
                f"below {MIN_PAIR_DELTA_E}"
            )
            raise ValueError(msg)
