import pytest

from penumbra.colour import contrast_ratio, delta_e, rgb, simulate


def test_reads_hex_as_red_green_blue_channels() -> None:
    channels = rgb("#80ACF8")

    assert channels == (128, 172, 248)


def test_contrast_of_black_on_white_is_21_to_1() -> None:
    ratio = contrast_ratio("#000000", "#FFFFFF")

    assert ratio == pytest.approx(21)


def test_contrast_of_near_black_on_white_is_19_8_to_1() -> None:
    ratio = contrast_ratio("#0A0A0A", "#FFFFFF")

    assert ratio == pytest.approx(19.80, abs=0.005)


def test_contrast_is_the_same_for_dark_text_on_a_light_background() -> None:
    light_on_dark = contrast_ratio("#C1C3D0", "#1D1D26")

    assert contrast_ratio("#1D1D26", "#C1C3D0") == light_on_dark


def test_delta_e_from_black_to_white_is_100() -> None:
    distance = delta_e("#000000", "#FFFFFF")

    assert distance == pytest.approx(100, abs=0.01)


def test_simulates_pure_red_under_protanopia() -> None:
    seen = simulate("#FF0000", "protanopia")

    assert seen == "#6D5F00"


def test_a_near_black_grey_looks_the_same_under_deuteranopia() -> None:
    seen = simulate("#0A0A0A", "deuteranopia")

    assert seen == "#0A0A0A"


def test_clamps_a_simulated_channel_above_full_brightness() -> None:
    seen = simulate("#FF0000", "tritanopia")

    assert seen == "#FF000F"
