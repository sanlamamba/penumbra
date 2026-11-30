import re

import pytest
from penumbra.palette import Palette

from page import TEMPLATES, css_vars
from screenshots.scenes import SCREENSHOTS
from screenshots.window import STYLESHEET, build


@pytest.mark.parametrize("slug", ["penumbra", "penumbra-light"])
def test_defines_every_css_variable_the_templates_use(
    slug: str, palettes: dict[str, Palette]
) -> None:
    templates = "".join(
        path.read_text(encoding="utf-8") for path in [*TEMPLATES.iterdir(), STYLESHEET]
    )
    used = set(re.findall(r"var\(--([\w-]+)", templates))
    set_by_scripts = set(re.findall(r"setProperty\('--([\w-]+)'", templates))

    pages = "".join(build(scene, palettes[slug], 1280, 800) for scene in SCREENSHOTS)

    assert sorted(used - set_by_scripts - set(re.findall(r"--([\w-]+):", pages))) == []


def test_defines_no_css_variable_the_templates_never_read(palettes: dict[str, Palette]) -> None:
    templates = "".join(
        path.read_text(encoding="utf-8") for path in [*TEMPLATES.iterdir(), STYLESHEET]
    )
    read = set(re.findall(r"(?:var\(|getPropertyValue\(')--([\w-]+)", templates))

    defined = set(re.findall(r"--([\w-]+):", css_vars(palettes["penumbra"], 1280, 800)))

    assert sorted(defined - read) == []
