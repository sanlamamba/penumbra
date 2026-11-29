"""The extension icon: an eclipse drawn in the palette's colours, as a deterministic PNG."""

import math

from penumbra.colour import rgb
from penumbra.palette import Palette
from penumbra.raster import blend, encode_png, inside

SIZE = 256
CENTRE = 128
DISC_RADIUS = 74
RING_RADIUS = 82
GLOW_START, GLOW_END, GLOW_ALPHA = 80, 120, 0.45
# (role, centre x, centre y, radius), drawn last.
ACCENT_DOTS = (("syntax.variable", 190, 66, 8), ("syntax.keyword", 208, 92, 5))


def icon_png(palette: Palette) -> bytes:
    rows = [b"".join(_pixel(palette, x, y) for x in range(SIZE)) for y in range(SIZE)]
    return encode_png(SIZE, SIZE, rows)


def _pixel(palette: Palette, x: int, y: int) -> bytes:
    """RGBA at pixel (x, y), measured from the pixel's centre."""
    r = math.hypot(x + 0.5 - CENTRE, y + 0.5 - CENTRE)
    panel = rgb(palette.roles["ui.panel"])

    glow = GLOW_ALPHA * min(max((GLOW_END - r) / (GLOW_END - GLOW_START), 0), 1)
    colour = blend(panel, rgb(palette.roles["ui.text_muted"]), glow)
    colour = blend(colour, rgb(palette.roles["ui.text_bright"]), inside(r, RING_RADIUS))
    colour = blend(colour, panel, inside(r, DISC_RADIUS))
    for role, dot_x, dot_y, radius in ACCENT_DOTS:
        distance = math.hypot(x + 0.5 - dot_x, y + 0.5 - dot_y)
        colour = blend(colour, rgb(palette.roles[role]), inside(distance, radius))

    return bytes(round(channel) for channel in colour) + b"\xff"
