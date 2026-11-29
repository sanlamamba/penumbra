"""A palette colour as a small round swatch, for the README's palette tables."""

import math

from penumbra.colour import rgb
from penumbra.palette import Palette
from penumbra.raster import blend, encode_png, inside

SIZE = 24
CENTRE = 12
RADIUS = 11
OUTLINE = 1


def swatch_png(palette: Palette, colour: str) -> bytes:
    """A filled circle on a transparent background, outlined in ui.text_muted so the darkest
    colours still show on a dark page."""
    fill = rgb(palette.colours[colour])
    outline = rgb(palette.roles["ui.text_muted"])
    rows = []
    for y in range(SIZE):
        row = b""
        for x in range(SIZE):
            r = math.hypot(x + 0.5 - CENTRE, y + 0.5 - CENTRE)
            pixel = blend(outline, fill, inside(r, RADIUS - OUTLINE))
            alpha = inside(r, RADIUS)
            row += bytes(round(channel) for channel in pixel) + bytes([round(255 * alpha)])
        rows.append(row)
    return encode_png(SIZE, SIZE, rows)
