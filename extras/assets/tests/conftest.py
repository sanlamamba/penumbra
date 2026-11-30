from pathlib import Path

import pytest
from penumbra.palette import Palette, load_palettes

REPO_ROOT = Path(__file__).parents[3]


@pytest.fixture
def palettes() -> dict[str, Palette]:
    return load_palettes(REPO_ROOT / "palettes")
