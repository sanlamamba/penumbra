"""The HTML of a VS Code window, built from a scene in scenes.py."""

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from penumbra.palette import Palette

from page import MARKDOWN_RENDERER, RESOURCES, attr_json, ci, document, esc, fi
from screenshots.markup import markup
from screenshots.scenes import (
    Editor,
    Explorer,
    Group,
    Panel,
    Preview,
    Scene,
    SourceControl,
    Tab,
)

STYLESHEET = Path(__file__).parent / "vscode.css"
# File extension → (highlighter language, status bar name).
LANGUAGES = {
    ".py": ("python", "Python"),
    ".ts": ("typescript", "TypeScript"),
    ".md": ("markdown", "Markdown"),
}
# Material Icon Theme names, by folder name, file name or extension.
FOLDER_ICONS = {
    "src": "folder-src",
    "tests": "folder-test",
    ".github": "folder-github",
    ".vscode": "folder-vscode",
    "docs": "folder-docs",
}
FILE_ICONS = {
    "readme.md": "readme",
    "license": "license",
    ".gitignore": "git",
    "package.json": "nodejs",
    "pyproject.toml": "python-misc",
    "uv.lock": "lock",
}
EXTENSION_ICONS = {".py": "python", ".ts": "typescript", ".md": "markdown"}
ACTIVITIES = (
    ("explorer", "files"),
    ("search", "search"),
    ("scm", "source-control"),
    ("debug", "debug-alt"),
    ("extensions", "extensions"),
)
PANEL_TABS = ("Problems", "Output", "Debug Console", "Terminal", "Ports")

type RowKind = Literal["file", "open", "closed"]


@dataclass(frozen=True)
class TreeRow:
    depth: int
    kind: RowKind
    name: str
    active: bool
    git: str | None


def build(scene: Scene, palette: Palette, width: int, height: int) -> str:
    """The whole page for scene, in palette's colours, width by height CSS pixels."""
    sidebar = scene["sidebar"]
    editors = [group["editor"] for group in scene["groups"]]
    columns = "48px auto minmax(0,1fr)" if sidebar else "48px minmax(0,1fr)"
    body = (
        f'<div class="wb">{_title_bar(scene["folder"])}'
        f'<div class="main" style="grid-template-columns:{columns}">'
        f"{_activity_bar(sidebar['view'] if sidebar else None, scene.get('badges', {}))}"
        f"{_sidebar(sidebar, scene['folder']) if sidebar else ''}"
        f'<div class="editor-area"><div class="groups">'
        f"{''.join(_group(group) for group in scene['groups'])}</div>"
        f"{_panel(scene['panel']) if 'panel' in scene else ''}</div></div>"
        f"{_status_bar(_first_code_editor(editors), scene.get('status_items', []))}</div>"
    )
    libraries = [MARKDOWN_RENDERER] if any("preview" in editor for editor in editors) else []
    return document(body, palette, width, height, STYLESHEET, libraries)


def parse_tree(text: str) -> list[TreeRow]:
    """The explorer rows of a scene's tree; see scenes.Explorer for the format."""
    rows = []
    for line in text.strip("\n").splitlines():
        depth = (len(line) - len(line.lstrip(" "))) // 2
        parts = line.split()
        kind: RowKind = "file"
        if parts[0] in ("v", ">"):
            kind = "open" if parts[0] == "v" else "closed"
            parts = parts[1:]
        name, flags = parts[0], parts[1:]
        git = next((flag for flag in flags if flag in ("M", "U")), None)
        rows.append(TreeRow(depth, kind, name, "*" in flags, git))
    return rows


def _first_code_editor(editors: list[Editor | Preview]) -> Editor:
    """The editor whose cursor and language the status bar shows."""
    for editor in editors:
        if "preview" not in editor:
            return editor
    msg = "a scene needs at least one code editor"
    raise ValueError(msg)


def _read(sample: str) -> str:
    return (RESOURCES / "samples" / sample).read_text(encoding="utf-8")


def _file_icon(name: str) -> str:
    lower = name.lower()
    return FILE_ICONS.get(lower) or EXTENSION_ICONS.get(Path(lower).suffix, "settings")


def _row_icon(row: TreeRow) -> str:
    if row.kind == "file":
        return _file_icon(row.name)
    folder = FOLDER_ICONS.get(row.name.lower(), "folder")
    return f"{folder}-open" if row.kind == "open" else folder


def _title_bar(folder: str) -> str:
    layout = "".join(
        ci(icon)
        for icon in ("layout-sidebar-left", "layout-panel", "layout-sidebar-right", "layout")
    )
    navigation = ci("arrow-left") + ci("arrow-right")
    return (
        '<div class="titlebar"><div class="lights"><i></i><i></i><i></i></div>'
        f'<span class="spacer"></span><span class="nav">{navigation}</span>'
        f'<div class="command-center">{ci("search")}{esc(folder)}</div><span class="spacer"></span>'
        f'<div class="title-actions">{layout}</div></div>'
    )


def _activity_bar(view: str | None, badges: dict[str, int]) -> str:
    items = []
    for key, icon in ACTIVITIES:
        badge = f'<span class="badge">{badges[key]}</span>' if key in badges else ""
        items.append(
            f'<div class="act{" is-active" if key == view else ""}">{ci(icon)}{badge}</div>'
        )
    items.append('<div class="grow"></div>')
    items += [
        f'<div class="act">{ci("account")}</div>',
        f'<div class="act">{ci("settings-gear")}</div>',
    ]
    return f'<div class="activitybar">{"".join(items)}</div>'


def _sidebar(sidebar: Explorer | SourceControl, folder: str) -> str:
    inner = (
        _explorer(sidebar, folder) if sidebar["view"] == "explorer" else _source_control(sidebar)
    )
    return f'<div class="sidebar" style="--sidebar-w:250px">{inner}</div>'


def _closed_sections(*titles: str) -> str:
    return "".join(
        f'<div class="sb-section is-closed">{ci("chevron-right")}{esc(title)}</div>'
        for title in titles
    )


def _explorer(explorer: Explorer, folder: str) -> str:
    rows = []
    for row in parse_tree(explorer["tree"]):
        is_folder = row.kind != "file"
        twisty = ci("chevron-down" if row.kind == "open" else "chevron-right") if is_folder else ""
        classes = ["row"]
        if row.active:
            classes.append("is-active")
        decoration = ""
        if row.git and not is_folder:
            classes.append(f"git-{row.git}")
            decoration = f'<span class="deco">{row.git}</span>'
        elif row.git:
            classes += [f"git-{row.git}", f"dir-{row.git}"]
            decoration = '<span class="dot"></span>'
        rows.append(
            f'<div class="{" ".join(classes)}" style="padding-left:{4 + row.depth * 8}px">'
            f'<span class="twisty">{twisty}</span>{fi(_row_icon(row))}'
            f'<span class="name">{esc(row.name)}</span>{decoration}</div>'
        )
    actions = "".join(ci(icon) for icon in ("new-file", "new-folder", "refresh", "collapse-all"))
    return (
        f'<div class="sb-title">Explorer<span class="actions">{ci("ellipsis")}</span></div>'
        f'<div class="sb-section">{ci("chevron-down")}{esc(folder)}'
        f'<span class="actions">{actions}</span></div>'
        f'<div class="tree">{"".join(rows)}</div>{_closed_sections("Outline", "Timeline")}'
    )


def _source_control(scm: SourceControl) -> str:
    rows = []
    for change in scm["changes"]:
        path = Path(change["path"])
        parent = "" if str(path.parent) == "." else str(path.parent)
        active = " is-active" if change.get("active") else ""
        rows.append(
            f'<div class="row git-{change["status"]}{active}" style="padding-left:20px">'
            f'{fi(_file_icon(path.name))}<span class="name">{esc(path.name)}</span>'
            f'<span class="desc">{esc(parent)}</span>'
            f'<span class="deco">{change["status"]}</span></div>'
        )
    actions = "".join(ci(icon) for icon in ("list-tree", "check", "refresh", "ellipsis"))
    return (
        f'<div class="sb-title">Source Control<span class="actions">{actions}</span></div>'
        f'<div class="sb-section">{ci("chevron-down")}Changes'
        f'<span class="count">{len(scm["changes"])}</span></div>'
        f'<div class="sb-scm"><div class="scm-input">{esc(scm["message"])}</div>'
        f'<div class="scm-button">{ci("check")}Commit</div></div>'
        f'<div class="tree">{"".join(rows)}</div>{_closed_sections("Graph")}'
    )


def _group(group: Group) -> str:
    return (
        f'<div class="group">{_tabs(group)}{_breadcrumbs(group.get("breadcrumbs", []))}'
        f"{_editor(group['editor'])}</div>"
    )


def _tab(tab: Tab) -> str:
    name = Path(tab["file"]).name
    classes = ["tab"]
    if tab.get("active"):
        classes.append("is-active")
    if tab.get("dirty"):
        classes.append("is-dirty")
    if "git" in tab:
        classes.append(f"git-{tab['git']}")
    if tab.get("preview"):
        icon, label = ci("open-preview", "ci-preview"), f"Preview {name}"
    else:
        icon, label = fi(_file_icon(name)), name
    close = ci("circle-filled") if tab.get("dirty") and not tab.get("active") else ci("close")
    return (
        f'<div class="{" ".join(classes)}">{icon}<span class="name">{esc(label)}</span>'
        f'<span class="close">{close}</span></div>'
    )


def _tabs(group: Group) -> str:
    actions = group.get("actions", ["split-horizontal", "ellipsis"])
    return (
        f'<div class="tabs">{"".join(_tab(tab) for tab in group["tabs"])}<div class="fill"></div>'
        f'<div class="group-actions">{"".join(ci(action) for action in actions)}</div></div>'
    )


def _breadcrumbs(crumbs: list[str | tuple[str, str]]) -> str:
    if not crumbs:
        return '<div class="crumbs" style="height:0"></div>'
    parts = []
    for i, crumb in enumerate(crumbs):
        if isinstance(crumb, tuple):
            icon, label = crumb
            parts.append(f'<span class="seg">{ci(icon, "sym")}{esc(label)}</span>')
        elif i == len(crumbs) - 1 or "." in crumb:
            parts.append(f'<span class="seg">{fi(_file_icon(crumb))}{esc(crumb)}</span>')
        else:
            parts.append(f'<span class="seg">{esc(crumb)}</span>')
    separator = f'<span class="sep">{ci("chevron-right")}</span>'
    return f'<div class="crumbs">{separator.join(parts)}</div>'


def _editor(editor: Editor | Preview) -> str:
    if "preview" in editor:
        return (
            '<div class="md-preview" data-markdown><script type="text/markdown">'
            f"{_read(editor['preview'])}</script></div>"
        )
    config = {
        "code": _read(editor["file"]),
        "lang": LANGUAGES[Path(editor["file"]).suffix][0],
        "firstLine": editor.get("first_line", 1),
        "cursor": editor["cursor"],
        "selection": editor.get("selection", []),
        "wordHighlight": editor.get("word_highlight", False),
        "tabSize": editor.get("tab_size", 4),
        "gutter": {str(line): change for line, change in editor.get("gutter", {}).items()},
        "hover": editor.get("hover"),
    }
    return f'<div data-editor="{attr_json(config)}"></div>'


def _panel(panel: Panel) -> str:
    tabs = "".join(
        f'<div class="pt{" is-active" if name == "Terminal" else ""}">{name}</div>'
        for name in PANEL_TABS
    )
    icons = "".join(
        ci(icon) for icon in ("add", "split-horizontal", "trash", "ellipsis", "chevron-up", "close")
    )
    return (
        f'<div class="panel" style="--panel-h:{panel["height"]}px"><div class="panel-tabs">{tabs}'
        f'<div class="actions">{ci("terminal")}<span>zsh</span>{icons}</div></div>'
        f'<pre class="terminal">{markup(_read(panel["terminal"]))}</pre></div>'
    )


def _status_bar(editor: Editor, items: list[str]) -> str:
    line, column = editor["cursor"]
    language = LANGUAGES[Path(editor["file"]).suffix][1]
    left = (
        f'<span class="item">{ci("git-branch")}main</span>'
        f'<span class="item">{ci("sync")}</span>'
        f'<span class="item">{ci("error")}0{ci("warning")}0</span>'
    )
    right = [
        f"Ln {line}, Col {column + 1}",
        f"Spaces: {editor.get('tab_size', 4)}",
        "UTF-8",
        "LF",
        f"{{ }} {language}",
        *items,
    ]
    spans = "".join(f'<span class="item">{esc(item)}</span>' for item in right)
    return (
        f'<div class="statusbar">{left}<span class="grow"></span>{spans}'
        f'<span class="item">{ci("bell")}</span></div>'
    )
