"""Colour science on #RRGGBB values: WCAG 2 contrast and OKLab distance."""

import math


def contrast_ratio(first: str, second: str) -> float:
    """WCAG 2 contrast ratio, from 1 (identical) to 21 (black on white)."""
    lighter, darker = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def delta_e(first: str, second: str) -> float:
    """OKLab distance times 100, with Björn Ottosson's matrices (https://bottosson.github.io/posts/oklab/)."""
    return 100 * math.dist(_oklab(first), _oklab(second))


def _linear_rgb(hex_value: str) -> tuple[float, float, float]:
    def linear(offset: int) -> float:
        channel = int(hex_value[offset : offset + 2], 16) / 255
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    return linear(1), linear(3), linear(5)


def _luminance(hex_value: str) -> float:
    red, green, blue = _linear_rgb(hex_value)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def _oklab(hex_value: str) -> tuple[float, float, float]:
    red, green, blue = _linear_rgb(hex_value)
    long = math.cbrt(0.4122214708 * red + 0.5363325363 * green + 0.0514459929 * blue)
    medium = math.cbrt(0.2119034982 * red + 0.6806995451 * green + 0.1073969566 * blue)
    short = math.cbrt(0.0883024619 * red + 0.2817188376 * green + 0.6299787005 * blue)
    return (
        0.2104542553 * long + 0.7936177850 * medium - 0.0040720468 * short,
        1.9779984951 * long - 2.4285922050 * medium + 0.4505937099 * short,
        0.0259040371 * long + 0.7827717662 * medium - 0.8086757660 * short,
    )
