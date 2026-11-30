"""What each screenshot shows. Add a Scene to SCREENSHOTS to get a new image.

"out" is relative to the repo root. Editor, preview and terminal files are in resources/samples/;
edit them freely. Lines start at 1, columns at 0.
"""

from typing import Literal, NotRequired, TypedDict, final

type GitStatus = Literal["M", "U"]
type LineChange = Literal["added", "modified"]


class Explorer(TypedDict):
    view: Literal["explorer"]
    # Indented 2 spaces per level: "v name" an open folder, "> name" a closed one, "name" a file.
    # After the name, "*" marks the selected row and M or U its git status.
    tree: str


class Change(TypedDict):
    path: str
    status: GitStatus
    active: NotRequired[bool]


class SourceControl(TypedDict):
    view: Literal["scm"]
    message: str
    changes: list[Change]


class Tab(TypedDict):
    file: str
    active: NotRequired[bool]
    dirty: NotRequired[bool]
    git: NotRequired[GitStatus]
    preview: NotRequired[bool]


class Hover(TypedDict):
    line: int
    col: int
    code: str


# @final lets mypy tell Editor from Preview by their keys.
@final
class Editor(TypedDict):
    file: str
    cursor: tuple[int, int]
    first_line: NotRequired[int]
    tab_size: NotRequired[int]
    word_highlight: NotRequired[bool]
    selection: NotRequired[list[tuple[int, int, int]]]  # (line, first column, last column)
    gutter: NotRequired[dict[int, LineChange]]
    hover: NotRequired[Hover]


@final
class Preview(TypedDict):
    preview: str  # the Markdown file to render


class Group(TypedDict):
    tabs: list[Tab]
    editor: Editor | Preview
    breadcrumbs: NotRequired[list[str | tuple[str, str]]]  # (codicon, label) for a symbol
    actions: NotRequired[list[str]]


class Panel(TypedDict):
    terminal: str
    height: int


class Scene(TypedDict):
    name: str
    out: str
    folder: str
    sidebar: Explorer | SourceControl | None
    groups: list[Group]
    badges: NotRequired[dict[str, int]]
    panel: NotRequired[Panel]
    status_items: NotRequired[list[str]]


HALO_TREE = """
> .github
> .vscode
> docs
v src
  v halo
    __init__.py
    retry.py  *  M
    timeout.py
> tests  M
  .gitignore
  LICENSE
  pyproject.toml  M
  README.md
  uv.lock
"""

SCREENSHOTS: list[Scene] = [
    {
        "name": "vscode-python",
        "out": "assets/vscode-python.png",
        "folder": "halo",
        "sidebar": {"view": "explorer", "tree": HALO_TREE},
        "badges": {"scm": 3},
        "groups": [
            {
                "tabs": [
                    {"file": "src/halo/retry.py", "active": True, "git": "M"},
                    {"file": "tests/test_retry.py", "git": "M"},
                    {"file": "pyproject.toml", "dirty": True},
                ],
                "breadcrumbs": ["src", "halo", "retry.py", ("symbol-method", "with_retry")],
                "editor": {
                    "file": "retry.py",
                    "first_line": 9,
                    "cursor": (30, 34),  # inside policy.delay(attempt)
                    "word_highlight": True,
                    "gutter": {18: "added", 19: "modified"},
                },
            }
        ],
        "panel": {"terminal": "terminal-vscode.txt", "height": 220},
        "status_items": ["3.12.4 ('.venv': venv)"],
    },
    {
        "name": "vscode-typescript",
        "out": "assets/vscode-typescript.png",
        "folder": "lumen",
        "sidebar": {
            "view": "scm",
            "message": "Expire entries after their TTL",
            "changes": [
                {"path": "src/cache.ts", "status": "M", "active": True},
                {"path": "src/options.ts", "status": "U"},
                {"path": "test/cache.test.ts", "status": "M"},
                {"path": "package.json", "status": "M"},
            ],
        },
        "badges": {"scm": 4},
        "groups": [
            {
                "tabs": [
                    {"file": "src/cache.ts", "active": True, "git": "M"},
                    {"file": "src/options.ts", "git": "U"},
                    {"file": "test/cache.test.ts", "git": "M"},
                ],
                "breadcrumbs": [
                    "src",
                    "cache.ts",
                    ("symbol-class", "LruCache"),
                    ("symbol-method", "get"),
                ],
                "editor": {
                    "file": "cache.ts",
                    "tab_size": 2,
                    "cursor": (25, 10),  # on "entry"
                    "word_highlight": True,
                    "gutter": {
                        5: "added",
                        25: "added",
                        26: "added",
                        27: "added",
                        28: "added",
                        29: "added",
                        30: "added",
                        36: "modified",
                    },
                    "hover": {"line": 25, "col": 8, "code": "const entry: Entry<V> | undefined"},
                },
            }
        ],
        "status_items": ["TypeScript 5.9"],
    },
    {
        "name": "vscode-markdown",
        "out": "assets/vscode-markdown.png",
        "folder": "halo",
        "sidebar": None,
        "groups": [
            {
                "tabs": [{"file": "README.md", "active": True}],
                "breadcrumbs": ["README.md", ("symbol-class", "halo")],
                "editor": {
                    "file": "README.md",
                    "tab_size": 2,
                    "cursor": (3, 43),
                    "selection": [(3, 32, 43)],
                },
                "actions": ["open-preview", "split-horizontal", "ellipsis"],
            },
            {
                "tabs": [{"file": "README.md", "active": True, "preview": True}],
                "editor": {"preview": "README.md"},
            },
        ],
    },
]
