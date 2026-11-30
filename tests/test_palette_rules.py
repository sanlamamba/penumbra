import json
import re
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from penumbra.palette import parse_palette

PALETTES = Path(__file__).parents[1] / "palettes"
DARK_TERMINAL = re.compile(r"^dark = \[.*?\]", re.MULTILINE | re.DOTALL)

scenarios("features")


def refusal_of(text: str, family: str) -> str | None:
    try:
        parse_palette(text, family)
    except ValueError as error:
        return str(error)
    return None


def replace_value(text: str, key: str, value: str) -> str:
    line = re.compile(rf'^{re.escape(key)} = ".*"$', re.MULTILINE)
    new_text, count = line.subn(lambda _: f'{key} = "{value}"', text)
    assert count == 1
    return new_text


def remove_line(text: str, key: str) -> str:
    line = re.compile(rf'^{re.escape(key)} = ".*"\n', re.MULTILINE)
    new_text, count = line.subn("", text)
    assert count == 1
    return new_text


def add_value(text: str, table: str, key: str, value: str) -> str:
    header = f"[{table}]\n"
    assert header in text
    return text.replace(header, f'{header}{key} = "{value}"\n', 1)


def dark_terminal(text: str) -> list[str]:
    match = DARK_TERMINAL.search(text)
    assert match is not None
    return re.findall(r'"(\w+)"', match[0])


def with_dark_terminal(text: str, names: list[str]) -> str:
    return DARK_TERMINAL.sub(lambda _: f"dark = {json.dumps(names)}", text, count=1)


@pytest.fixture
def family_text() -> str:
    return (PALETTES / "family.toml").read_text(encoding="utf-8")


@given("every variant in palettes/variants/", target_fixture="palette_texts")
def every_variant() -> dict[str, str]:
    return {
        path.stem: path.read_text(encoding="utf-8")
        for path in (PALETTES / "variants").glob("*.toml")
    }


@given(parsers.parse('the "{slug}" palette'), target_fixture="palette_text")
def one_palette(slug: str) -> str:
    return (PALETTES / "variants" / f"{slug}.toml").read_text(encoding="utf-8")


@given(parsers.parse('the appearance is "{appearance}"'), target_fixture="palette_text")
def set_appearance(palette_text: str, appearance: str) -> str:
    return replace_value(palette_text, "appearance", appearance)


@given(parsers.parse('colour "{colour}" is "{value}"'), target_fixture="palette_text")
def set_colour(palette_text: str, colour: str, value: str) -> str:
    return replace_value(palette_text, colour, value)


@given(parsers.parse('the variant has no colour "{colour}"'), target_fixture="palette_text")
def remove_colour(palette_text: str, colour: str) -> str:
    return remove_line(palette_text, colour)


@given(
    parsers.parse('the variant adds colour "{colour}" as "{value}"'), target_fixture="palette_text"
)
def add_colour(palette_text: str, colour: str, value: str) -> str:
    return add_value(palette_text, "colors", colour, value)


@given("the variant claims to be colour-blind safe", target_fixture="palette_text")
def claim_colour_blind_safe(palette_text: str) -> str:
    assert "\n[colors]\n" in palette_text
    return palette_text.replace("\n[colors]\n", "\ncolour_blind_safe = true\n\n[colors]\n", 1)


@given(parsers.parse('the family adds colour "{colour}"'), target_fixture="family_text")
def add_family_colour(family_text: str, colour: str) -> str:
    assert "colours = [\n" in family_text
    return family_text.replace("colours = [\n", f'colours = [\n    "{colour}",\n', 1)


@given(
    parsers.parse('the variant points role "{role}" at "{colour}"'), target_fixture="palette_text"
)
def override_role(palette_text: str, role: str, colour: str) -> str:
    group, key = role.split(".")
    return f'{palette_text}\n[roles.{group}]\n{key} = "{colour}"\n'


@given(parsers.parse('role "{role}" points at "{colour}"'), target_fixture="family_text")
def set_role(family_text: str, role: str, colour: str) -> str:
    return replace_value(family_text, role.split(".")[1], colour)


@given(parsers.parse('a new role "{role}" points at "{colour}"'), target_fixture="family_text")
def add_role(family_text: str, role: str, colour: str) -> str:
    group, key = role.split(".")
    return add_value(family_text, f"roles.{group}", key, colour)


@given(parsers.parse('role "{role}" is removed'), target_fixture="family_text")
def remove_role(family_text: str, role: str) -> str:
    return remove_line(family_text, role.split(".")[1])


@given(parsers.parse('role "{role}" is styled "{style}"'), target_fixture="family_text")
def set_style(family_text: str, role: str, style: str) -> str:
    return replace_value(family_text, f'"{role}"', style)


@given(parsers.parse('a new style for role "{role}" is "{style}"'), target_fixture="family_text")
def add_style(family_text: str, role: str, style: str) -> str:
    return add_value(family_text, "styles", f'"{role}"', style)


@given("the last dark terminal colour is removed", target_fixture="family_text")
def remove_last_terminal_colour(family_text: str) -> str:
    return with_dark_terminal(family_text, dark_terminal(family_text)[:-1])


@given(parsers.parse('dark terminal colour {slot:d} is "{colour}"'), target_fixture="family_text")
def set_terminal_colour(family_text: str, slot: int, colour: str) -> str:
    names = dark_terminal(family_text)
    names[slot] = colour
    return with_dark_terminal(family_text, names)


@when("they are checked", target_fixture="refusals")
def check_every_palette(palette_texts: dict[str, str], family_text: str) -> dict[str, str]:
    return {
        slug: message
        for slug, text in palette_texts.items()
        if (message := refusal_of(text, family_text)) is not None
    }


@when("the palette is checked", target_fixture="refusal")
def check_palette(palette_text: str, family_text: str) -> str | None:
    return refusal_of(palette_text, family_text)


@then("none is refused")
def none_refused(refusals: dict[str, str]) -> None:
    assert refusals == {}


@then("it is accepted")
def accepted(refusal: str | None) -> None:
    assert refusal is None


@then(parsers.parse('it is refused with "{message}"'))
def refused_with(refusal: str | None, message: str) -> None:
    assert refusal == message
