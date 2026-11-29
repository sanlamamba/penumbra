"""The legibility rules every theme variant meets, measured against its own background."""

import itertools
from collections.abc import Mapping

from penumbra_eclipse.colour import contrast_ratio, delta_e

MIN_CONTRAST = {"ui.text": 9, "syntax.comment": 5}
MIN_SYNTAX_CONTRAST = 6
MIN_DELTA_E = 10


def check_legibility(colours: Mapping[str, str], role_colours: Mapping[str, str]) -> None:
    """Raise ValueError unless text and syntax colours have enough WCAG 2 contrast on
    ui.background and every pair of distinct syntax colours is at least MIN_DELTA_E apart.

    colours maps colour name to hex; role_colours maps every role to a colour name.
    """
    syntax_roles = [role for role in role_colours if role.startswith("syntax.")]
    minimums = {
        role: MIN_CONTRAST.get(role, MIN_SYNTAX_CONTRAST)
        for role in sorted(role_colours)
        if role in MIN_CONTRAST or role in syntax_roles
    }

    background = colours[role_colours["ui.background"]]
    for role, minimum in minimums.items():
        ratio = contrast_ratio(colours[role_colours[role]], background)
        if ratio < minimum:
            msg = f"role {role!r} contrast {ratio:.2f}:1 is below {minimum}:1"
            raise ValueError(msg)

    syntax_colours = sorted({role_colours[role] for role in syntax_roles})
    for first, second in itertools.combinations(syntax_colours, 2):
        distance = delta_e(colours[first], colours[second])
        if distance < MIN_DELTA_E:
            msg = (
                f"syntax colours {first!r} and {second!r} are only ΔE {distance:.1f} apart, "
                f"below {MIN_DELTA_E}"
            )
            raise ValueError(msg)
