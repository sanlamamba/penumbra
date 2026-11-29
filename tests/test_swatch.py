import struct
import zlib
from pathlib import Path

from penumbra.colour import rgb
from penumbra.palette import parse_palette
from penumbra.swatch import swatch_png

PALETTE = parse_palette(
    (Path(__file__).parents[1] / "palettes" / "penumbra.toml").read_text(encoding="utf-8")
)

type Pixel = tuple[int, int, int, int]


def decode(png: bytes) -> list[list[Pixel]]:
    """The RGBA pixels of a PNG written with filter type 0 on every row."""
    width, height = struct.unpack(">II", png[16:24])
    # Signature and IHDR take 33 bytes, IDAT's length and type 8 more; its CRC and IEND end it.
    raw = zlib.decompress(png[41:-16])
    stride = 1 + 4 * width
    return [
        [(row[1 + 4 * x], row[2 + 4 * x], row[3 + 4 * x], row[4 + 4 * x]) for x in range(width)]
        for row in (raw[y * stride : (y + 1) * stride] for y in range(height))
    ]


def test_is_a_24_by_24_png() -> None:
    png = swatch_png(PALETTE, "sky")

    assert (png[:8], struct.unpack(">II", png[16:24])) == (b"\x89PNG\r\n\x1a\n", (24, 24))


def test_fills_the_centre_with_the_colour() -> None:
    pixels = decode(swatch_png(PALETTE, "sky"))

    assert pixels[12][12] == (*rgb("#80ACF8"), 255)


def test_outlines_the_circle_in_muted_text_so_dark_colours_show_on_dark_pages() -> None:
    pixels = decode(swatch_png(PALETTE, "umbra"))

    assert pixels[12][1][:3] == rgb(PALETTE.roles["ui.text_muted"])


def test_leaves_the_corners_transparent() -> None:
    pixels = decode(swatch_png(PALETTE, "sky"))

    assert pixels[0][0][3] == 0
