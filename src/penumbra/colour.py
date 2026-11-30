"""Colour science on #RRGGBB values: WCAG 2 contrast, OKLab distance, colour blindness."""

import math
from typing import Literal

type Deficiency = Literal["protanopia", "deuteranopia", "tritanopia"]

# Machado, Oliveira & Fernandes (2009), Table 1, severity 1.0, applied to linear RGB:
# https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html
DEFICIENCIES: dict[Deficiency, tuple[tuple[float, float, float], ...]] = {
    "protanopia": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "deuteranopia": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "tritanopia": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}


def contrast_ratio(first: str, second: str) -> float:
    """WCAG 2 contrast ratio, from 1 (identical) to 21 (black on white)."""
    lighter, darker = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def delta_e(first: str, second: str) -> float:
    """OKLab distance times 100, with Björn Ottosson's matrices (https://bottosson.github.io/posts/oklab/)."""
    return 100 * math.dist(_oklab(first), _oklab(second))


def simulate(hex_value: str, deficiency: Deficiency) -> str:
    """How hex_value looks to someone with the deficiency, as #RRGGBB."""

    def encode(channel: float) -> str:
        channel = min(max(channel, 0), 1)
        srgb = 12.92 * channel if channel <= 0.0031308 else 1.055 * channel ** (1 / 2.4) - 0.055
        return f"{round(255 * srgb):02X}"

    linear = _linear_rgb(hex_value)
    return "#" + "".join(
        encode(sum(weight * value for weight, value in zip(row, linear, strict=True)))
        for row in DEFICIENCIES[deficiency]
    )


def rgb(hex_value: str) -> tuple[int, int, int]:
    return int(hex_value[1:3], 16), int(hex_value[3:5], 16), int(hex_value[5:7], 16)


def _linear_rgb(hex_value: str) -> tuple[float, float, float]:
    def linear(channel_byte: int) -> float:
        channel = channel_byte / 255
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = rgb(hex_value)
    return linear(red), linear(green), linear(blue)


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
