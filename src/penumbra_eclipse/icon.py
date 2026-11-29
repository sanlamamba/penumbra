"""The extension icon: an eclipse drawn in the palette's colours, as a deterministic PNG."""

import math
import struct
import zlib

from penumbra_eclipse.colour import rgb
from penumbra_eclipse.palette import Palette

SIZE = 256
CENTRE = 128
DISC_RADIUS = 74
RING_RADIUS = 82
GLOW_START, GLOW_END, GLOW_ALPHA = 80, 120, 0.45
# (role, centre x, centre y, radius), drawn last.
ACCENT_DOTS = (("syntax.variable", 190, 66, 8), ("syntax.keyword", 208, 92, 5))

type Pixel = tuple[float, float, float]


def icon_png(palette: Palette) -> bytes:
    rows = b"".join(
        b"\x00" + b"".join(_pixel(palette, x, y) for x in range(SIZE)) for y in range(SIZE)
    )
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 6, 0, 0, 0))
        + _chunk(b"IDAT", zlib.compress(rows, 9))
        + _chunk(b"IEND", b"")
    )


def _pixel(palette: Palette, x: int, y: int) -> bytes:
    """RGBA at pixel (x, y), measured from the pixel's centre."""
    r = math.hypot(x + 0.5 - CENTRE, y + 0.5 - CENTRE)
    panel = rgb(palette.roles["ui.panel"])

    glow = GLOW_ALPHA * min(max((GLOW_END - r) / (GLOW_END - GLOW_START), 0), 1)
    colour = _blend(panel, rgb(palette.roles["ui.text_muted"]), glow)
    colour = _blend(colour, rgb(palette.roles["ui.text_bright"]), _inside(r, RING_RADIUS))
    colour = _blend(colour, panel, _inside(r, DISC_RADIUS))
    for role, dot_x, dot_y, radius in ACCENT_DOTS:
        distance = math.hypot(x + 0.5 - dot_x, y + 0.5 - dot_y)
        colour = _blend(colour, rgb(palette.roles[role]), _inside(distance, radius))

    return bytes(round(channel) for channel in colour) + b"\xff"


def _inside(distance: float, radius: float) -> float:
    """How much of a pixel lies inside a circle, blending its edge over one pixel."""
    return min(max(radius - distance + 0.5, 0), 1)


def _blend(base: Pixel, top: tuple[int, int, int], alpha: float) -> Pixel:
    return (
        base[0] + (top[0] - base[0]) * alpha,
        base[1] + (top[1] - base[1]) * alpha,
        base[2] + (top[2] - base[2]) * alpha,
    )


def _chunk(kind: bytes, payload: bytes) -> bytes:
    return (
        struct.pack(">I", len(payload))
        + kind
        + payload
        + struct.pack(">I", zlib.crc32(kind + payload))
    )
