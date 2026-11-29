"""Antialiased drawing helpers and a PNG encoder, with the standard library only."""

import struct
import zlib

type Pixel = tuple[float, float, float]


def encode_png(width: int, height: int, rgba_rows: list[bytes]) -> bytes:
    """An 8-bit RGBA PNG from rows of 4 bytes (R, G, B, A) per pixel."""
    raw = b"".join(b"\x00" + row for row in rgba_rows)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
        + _chunk(b"IDAT", zlib.compress(raw, 9))
        + _chunk(b"IEND", b"")
    )


def inside(distance: float, radius: float) -> float:
    """How much of a pixel lies inside a circle, blending its edge over one pixel."""
    return min(max(radius - distance + 0.5, 0), 1)


def blend(base: Pixel, top: tuple[int, int, int], alpha: float) -> Pixel:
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
