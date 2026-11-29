import json
import re
from pathlib import Path

from pytest_bdd import given, parsers, scenarios, then, when

from penumbra_eclipse.palette import parse_palette

PALETTES = Path(__file__).parents[1] / "palettes"
ANSI_LIST = re.compile(r"^ansi = \[.*?\]", re.MULTILINE | re.DOTALL)

scenarios("features")


def refusal_of(text: str) -> str | None:
    try:
        parse_palette(text)
    except ValueError as error:
        return str(error)
    return None


def replace_value(text: str, key: str, value: str) -> str:
    line = re.compile(rf'^{re.escape(key)} = ".*"$', re.MULTILINE)
    new_text, count = line.subn(lambda _: f'{key} = "{value}"', text)
    assert count == 1
    return new_text


def add_value(text: str, table: str, key: str, value: str) -> str:
    header = f"[{table}]\n"
    assert header in text
    return text.replace(header, f'{header}{key} = "{value}"\n', 1)


def ansi_names(text: str) -> list[str]:
    match = ANSI_LIST.search(text)
    assert match is not None
    return re.findall(r'"(\w+)"', match[0])


def with_ansi_names(text: str, names: list[str]) -> str:
    return ANSI_LIST.sub(lambda _: f"ansi = {json.dumps(names)}", text, count=1)


@given("every palette in palettes/", target_fixture="palette_texts")
def every_palette() -> dict[str, str]:
    return {path.stem: path.read_text(encoding="utf-8") for path in PALETTES.glob("*.toml")}


@given(parsers.parse('the "{slug}" palette'), target_fixture="palette_text")
def one_palette(slug: str) -> str:
    return (PALETTES / f"{slug}.toml").read_text(encoding="utf-8")


@given(parsers.parse('the appearance is "{appearance}"'), target_fixture="palette_text")
def set_appearance(palette_text: str, appearance: str) -> str:
    return replace_value(palette_text, "appearance", appearance)


@given(parsers.parse('colour "{colour}" is "{value}"'), target_fixture="palette_text")
def set_colour(palette_text: str, colour: str, value: str) -> str:
    return replace_value(palette_text, colour, value)


@given(parsers.parse('a new colour "{colour}" is "{value}"'), target_fixture="palette_text")
def add_colour(palette_text: str, colour: str, value: str) -> str:
    return add_value(palette_text, "colors", colour, value)


@given(parsers.parse('role "{role}" points at "{colour}"'), target_fixture="palette_text")
def set_role(palette_text: str, role: str, colour: str) -> str:
    return replace_value(palette_text, role.split(".")[1], colour)


@given(parsers.parse('a new role "{role}" points at "{colour}"'), target_fixture="palette_text")
def add_role(palette_text: str, role: str, colour: str) -> str:
    group, key = role.split(".")
    return add_value(palette_text, f"roles.{group}", key, colour)


@given(parsers.parse('role "{role}" is removed'), target_fixture="palette_text")
def remove_role(palette_text: str, role: str) -> str:
    line = re.compile(rf'^{re.escape(role.split(".")[1])} = ".*"\n', re.MULTILINE)
    new_text, count = line.subn("", palette_text)
    assert count == 1
    return new_text


@given(parsers.parse('role "{role}" is styled "{style}"'), target_fixture="palette_text")
def set_style(palette_text: str, role: str, style: str) -> str:
    return replace_value(palette_text, f'"{role}"', style)


@given(parsers.parse('a new style for role "{role}" is "{style}"'), target_fixture="palette_text")
def add_style(palette_text: str, role: str, style: str) -> str:
    return add_value(palette_text, "styles", f'"{role}"', style)


@given("the last terminal colour is removed", target_fixture="palette_text")
def remove_last_terminal_colour(palette_text: str) -> str:
    return with_ansi_names(palette_text, ansi_names(palette_text)[:-1])


@given(parsers.parse('terminal colour {slot:d} is "{colour}"'), target_fixture="palette_text")
def set_terminal_colour(palette_text: str, slot: int, colour: str) -> str:
    names = ansi_names(palette_text)
    names[slot] = colour
    return with_ansi_names(palette_text, names)


@when("they are checked", target_fixture="refusals")
def check_every_palette(palette_texts: dict[str, str]) -> dict[str, str]:
    return {
        slug: message
        for slug, text in palette_texts.items()
        if (message := refusal_of(text)) is not None
    }


@when("the palette is checked", target_fixture="refusal")
def check_palette(palette_text: str) -> str | None:
    return refusal_of(palette_text)


@then("none is refused")
def none_refused(refusals: dict[str, str]) -> None:
    assert refusals == {}


@then("it is accepted")
def accepted(refusal: str | None) -> None:
    assert refusal is None


@then(parsers.parse('it is refused with "{message}"'))
def refused_with(refusal: str | None, message: str) -> None:
    assert refusal == message
