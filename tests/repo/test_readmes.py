import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parents[2]
# The store page needs absolute URLs; the release workflow pins raw/main/ to the released commit.
RAW_MAIN = "https://github.com/sanlamamba/penumbra/raw/main/"
IMAGE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)\)|<img src="([^"]+)"')


def _repo_images(readme: Path) -> list[str]:
    """The repo files readme shows as images, relative to the repo root; other hosts are skipped."""
    links = [a or b for a, b in IMAGE.findall(readme.read_text(encoding="utf-8"))]
    local = [link for link in links if not link.startswith("https://")]
    return [
        *(str((readme.parent / link).resolve().relative_to(REPO_ROOT)) for link in local),
        *(link.removeprefix(RAW_MAIN) for link in links if link.startswith(RAW_MAIN)),
    ]


@pytest.mark.parametrize("readme", ["README.md", "vscode/README.md"])
def test_shows_only_committed_images(readme: str) -> None:
    images = _repo_images(REPO_ROOT / readme)

    assert images
    assert [image for image in images if not (REPO_ROOT / image).is_file()] == []
