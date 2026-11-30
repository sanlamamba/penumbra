import pytest
from penumbra.palette import Palette

from screenshots.scenes import SCREENSHOTS, Scene
from screenshots.window import TreeRow, build, parse_tree


@pytest.mark.parametrize(
    ("line", "row"),
    [
        ("v src", TreeRow(depth=0, kind="open", name="src", active=False, git=None)),
        ("> tests", TreeRow(depth=0, kind="closed", name="tests", active=False, git=None)),
        ("  retry.py", TreeRow(depth=1, kind="file", name="retry.py", active=False, git=None)),
        ("retry.py  *", TreeRow(depth=0, kind="file", name="retry.py", active=True, git=None)),
        ("retry.py  M", TreeRow(depth=0, kind="file", name="retry.py", active=False, git="M")),
    ],
    ids=["open folder", "closed folder", "nested file", "selected row", "git status"],
)
def test_reads_a_tree_line(line: str, row: TreeRow) -> None:
    rows = parse_tree(line)

    assert rows == [row]


@pytest.mark.parametrize("scene", SCREENSHOTS, ids=[scene["name"] for scene in SCREENSHOTS])
def test_builds_the_screenshot_in_the_variant_colours(
    scene: Scene, palettes: dict[str, Palette]
) -> None:
    dusk = palettes["penumbra-dusk"]

    page = build(scene, dusk, 1280, 800)

    assert f"--bg:{dusk.roles['ui.background']}" in page


def test_rejects_a_scene_without_a_code_editor(palettes: dict[str, Palette]) -> None:
    scene: Scene = {
        "name": "preview-only",
        "out": "assets/preview-only.png",
        "folder": "halo",
        "sidebar": None,
        "groups": [
            {"tabs": [{"file": "README.md", "active": True}], "editor": {"preview": "README.md"}}
        ],
    }

    with pytest.raises(ValueError, match="at least one code editor"):
        build(scene, palettes["penumbra"], 1280, 800)
