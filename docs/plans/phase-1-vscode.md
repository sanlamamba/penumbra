# Phase 1 plan: repo, palette and the VS Code theme

> **Done** 2026-11-29: released as `vscode-v0.1.0` (`slamamba.penumbra-theme`). Kept as the record
> of how Phase 1 was built; names changed during it (see TODO.md decision 1).

Build plan for the agent implementing Phase 1 of [TODO.md](../../TODO.md). Read TODO.md (the
decisions table) and every file in [docs/](..) first; they are settled and not to be re-asked.
Follow the author's global working agreement (test-first, minimal code, no suppressions, no
commits without asking).

## Goal

A VS Code colour theme generated from `palettes/*.toml`, previewable in VS Code locally, with
`just check` green; then a packaged `.vsix` checked locally, and a manually run release workflow
ready for Phase 2. Version 0.1.0. Nothing is committed, pushed or published.

Order: steps 1–8 build and preview the theme; steps 9–10 (packaging, release workflow) start only
once the author is happy with the preview.

## Starting state

The repo holds only `README.md`, `TODO.md` and `docs/`. There is no `.git` yet.

## Environment facts (verified 2026-11-29)

- uv 0.13.9 is installed and resolves CPython 3.14.10 for `requires-python = ">=3.14,<3.15"`.
- just 1.59.0, prek and gh are installed; VS Code is 1.148.0.
- Node is **not** installed. Step 9 installs Node LTS for the user (approved), only for `vsce`.
- Claude Code's Bash sandbox allows writes in `~/projects/penumbra-eclipse`; installing Node
  writes outside it and needs the user's approval.
- The author's dotfiles are at `~/projects/backups`. The reference material lives there:
  - `templates/python/`: the project skeleton to copy;
  - `scripts/penumbra.py`: `TOKEN_RULES` (TextMate scopes per meaning);
  - `stow/vscode/.vscode-remote/data/Machine/settings.json`: the current VS Code overrides
    (`workbench.colorCustomizations`, `editor.tokenColorCustomizations`), roughly 60 keys that the
    theme must cover and extend. Read the staged version with
    `git -C ~/projects/backups show :stow/vscode/.vscode-remote/data/Machine/settings.json`.

## Steps

### 1. Skeleton

1. `git init -b main`.
2. Copy from `~/projects/backups/templates/python/`: `.gitignore`, `.pre-commit-config.yaml`,
   `justfile`, `.github/workflows/ci.yml`, and `pyproject.toml` (not `.gitlab-ci.yml`, `.vscode/`,
   `README.md` or the example test), then adapt:
   - `name = "penumbra"`, `version = "0.1.0"`, a one-line `description`, and
     `requires-python = ">=3.14,<3.15"` without the template's DSS comment;
   - `example_pipeline` becomes `penumbra` (mypy comment, `[tool.coverage.run] source_pkgs`);
   - keep the dev group pins and every tool setting unchanged;
   - no runtime dependencies, and no `build` group yet (Jinja2 waits for the first text port).
3. `LICENSE`: MIT, copyright 2026 San Lamamba P.
4. `src/penumbra/__init__.py` with a one-line docstring, like the template's.
5. `uv lock`, `uv sync`, `prek install`.
6. Add a `generate` recipe to the justfile (step 4). `check` stays exactly as in the template;
   staleness is a test (step 4), so CI needs no extra step.

### 2. `palettes/penumbra.toml`

One file per theme variant (decision 15); Phase 1 has only this one. Exactly this content (hex
values from the dotfiles' `scripts/penumbra.py`):

```toml
# One theme variant; every port is generated from the files in palettes/. Hex values appear only
# in [colors]; roles name what a colour means, and ports only ever ask for roles. Rules are in
# docs/palette.md.

name = "Penumbra"
appearance = "dark"

[colors]
umbra = "#15151E"
penumbra = "#1D1D26"
twilight = "#252530"
shadowband = "#31313F"
limb = "#363645"
antumbra = "#3B3B4F"
dust = "#616270"
haze = "#838595"
earthshine = "#918CB8"
corona = "#C1C3D0"
photosphere = "#E3E4EC"
chromosphere = "#F37574"
horizon = "#F09C5B"
gold = "#EACB72"
aurora = "#8CCB6A"
diamond = "#62CBD0"
sky = "#80ACF8"
prominence = "#E28AD8"

[roles.ui]
background = "penumbra"
panel = "umbra"
line_highlight = "twilight"
border = "limb"
selection = "antumbra"
invisible = "dust"
text_muted = "haze"
text = "corona"
text_bright = "photosphere"
focus = "sky"
link = "diamond"

[roles.syntax]
comment = "earthshine"
keyword = "prominence"
operator = "diamond"
function = "sky"
type = "gold"
variable = "chromosphere"
string = "aurora"
constant = "horizon"

[roles.diff]
added = "aurora"
deleted = "chromosphere"
modified = "gold"
conflict = "horizon"

[roles.status]
error = "chromosphere"
warning = "gold"

[styles]
"syntax.comment" = "italic"
"syntax.keyword" = "italic"

[terminal]
# ANSI 0-15. Bright variants keep the same hue; only black and white step up.
ansi = [
    "shadowband", "chromosphere", "aurora", "gold", "sky", "prominence", "diamond", "corona",
    "haze", "chromosphere", "aurora", "gold", "sky", "prominence", "diamond", "photosphere",
]
```

Why the roles look like this:

- Roles are the README's meanings, and only the ones the VS Code port uses. Add a role when a
  port needs it, never ahead.
- There is no `syntax.punctuation`: dust is 2.9:1 on the background and would break the 6:1
  rule. Whitespace uses `ui.invisible`; punctuation stays in `ui.text`.
- `status.warning` is gold, as in the current overrides (`editorWarning.foreground`).
- The ANSI order is the one in `penumbra.py`.

Measured on these values: text 9.54:1; the lowest syntax contrast is chromosphere at 6.06:1; the
comment is 5.29:1; the closest syntax pair is chromosphere and horizon at ΔE 10.4.

### 3. `palette.py`, test-first

Public API: `parse_palette(text: str) -> Palette`. `Palette` is a frozen dataclass with
`name: str`, `appearance: Appearance` (`Literal["dark", "light"]`),
`roles: Mapping[str, str]` (`"syntax.keyword"` → `"#E28AD8"`), `styles: Mapping[str, str]`
(role → style) and `ansi: tuple[str, ...]` (16 hex values). Ports receive a `Palette` and never
see colour names.

`palette.py` holds the role schema as a `frozenset` `ROLES` (the 25 roles above). It raises
`ValueError` (no new exception type: nothing handles a bad palette differently) with these
messages, checked in this order:

| Rule | Message |
|---|---|
| appearance | `appearance must be 'dark' or 'light', got 'dim'` |
| hex format | `colour 'penumbra' is not a #RRGGBB hex value: '#1D1D2'` |
| missing role | `missing roles: syntax.keyword` (sorted, comma-joined) |
| unknown role | `unknown roles: syntax.sparkle` |
| role → colour | `role 'syntax.keyword' points at unknown colour 'pink'` |
| ANSI count | `terminal.ansi needs 16 colours, got 15` |
| ANSI → colour | `terminal.ansi slot 0 points at unknown colour 'void'` |
| unused colour | `colour 'nova' is not used by any role or ANSI slot` |
| style role | `style for unknown role 'syntax.sparkle'` |
| style value | `role 'syntax.keyword' has unknown style 'wavy'` (allowed: italic, bold, underline) |
| contrast | `role 'ui.text' contrast 3.41:1 is below 9:1`: ui.text ≥ 9, syntax.comment ≥ 5, other syntax.* ≥ 6, all against ui.background (WCAG 2) |
| ΔE | `syntax colours 'chromosphere' and 'horizon' are only ΔE 2.1 apart, below 10`: every pair of distinct syntax colours, OKLab distance × 100, names sorted |

OKLab uses Björn Ottosson's matrices (https://bottosson.github.io/posts/oklab/) and `math.cbrt`.
Don't validate the TOML's structure (tables vs strings): the file belongs to this repo.

Tests parse the real `palettes/penumbra.toml`:

- `tests/test_palette.py` (plain pytest, what a palette reads as): `name` and `appearance`; the
  role `syntax.keyword` resolves to `#E28AD8`; `styles` equals the two italic entries; `ansi`
  slots 0, 8 and 15 are `#31313F`, `#838595` and `#E3E4EC`.
- The rules are BDD (`pytest-bdd`, dev group), chosen by the author so the rules read as a spec
  every variant must meet; this goes past the global testing rule "Gherkin only where the project
  already uses it" on purpose. `tests/features/legibility.feature` holds WCAG contrast and ΔE,
  `tests/features/consistency.feature` the structural rules; `tests/test_palette_rules.py` holds
  the step definitions. Each rejection scenario starts from the real palette, changes one thing
  in domain words ("colour "corona" is "#6E7080"", "role "syntax.keyword" is removed"), and
  expects the exact message above. Replacement values break only that rule: corona `#6E7080`,
  chromosphere `#A85050`, earthshine `#6E6A90`, horizon `#F47A75` (next to chromosphere). One
  scenario checks every file in `palettes/`, so a new variant meets the rules without anyone
  adding it to a test.

### 4. VS Code theme, test-first

`src/penumbra/vscode.py`:

- `color_theme(palette: Palette) -> ColorTheme`. `ColorTheme`, `TokenRule` and `TokenSettings`
  are `TypedDict`s, so tests index them without casts or `# type: ignore`.
- `ColorTheme` keys: `name` and `type` from the palette's `name` and `appearance`,
  `semanticHighlighting` true, `colors`, `tokenColors`, `semanticTokenColors`.
- Every colour value is a role's hex, optionally with a two-digit alpha suffix. No hex literals
  anywhere in the code.

**Workbench colours.** The map below is a module constant, VS Code key → role (`role@alpha` means
the role's hex plus that alpha). Before writing it, check every key exists in the theme colour
reference (`microsoft/vscode-docs`, `api/references/theme-color.md`). The colours are settled:
don't change any value below (see TODO.md, "Review later"). It covers the dotfiles' overrides
plus what a theme without Dark Modern underneath needs, so no surface falls back to VS Code's
grey-blue defaults.

| Area | Keys → role |
|---|---|
| base | `foreground` text, `descriptionForeground` text_muted, `disabledForeground` invisible, `errorForeground` status.error, `focusBorder` focus, `selection.background` selection, `icon.foreground` text, `widget.border` border, `widget.shadow` panel@80, `sash.hoverBorder` focus, `textLink.foreground`/`textLink.activeForeground` link, `textPreformat.foreground` text_bright, `textBlockQuote.background` line_highlight, `textBlockQuote.border` border, `textCodeBlock.background` panel, `textSeparator.foreground` border |
| buttons, badges | `button.background` focus, `button.foreground` background, `button.hoverBackground` focus@CC, `button.secondaryBackground` selection, `button.secondaryForeground` text, `button.secondaryHoverBackground` border, `badge.background` focus, `badge.foreground` background, `progressBar.background` focus |
| inputs | `input.background` panel, `input.border` border, `input.foreground` text, `input.placeholderForeground` text_muted, `inputOption.activeBorder` focus, `inputOption.activeBackground` focus@33, `inputValidation.{error,warning,info}Border` status.error/status.warning/focus, `inputValidation.{error,warning,info}Background` panel, `dropdown.{background,listBackground}` panel, `dropdown.border` border, `dropdown.foreground` text, `checkbox.background` panel, `checkbox.border` border, `checkbox.foreground` text |
| scrollbars | `scrollbar.shadow` panel, `scrollbarSlider.background` selection@80, `scrollbarSlider.hoverBackground` selection, `scrollbarSlider.activeBackground` text_muted@80 |
| lists, trees | `list.activeSelectionBackground` selection, `list.activeSelectionForeground` text_bright, `list.inactiveSelectionBackground` line_highlight, `list.hoverBackground` line_highlight, `list.focusOutline` focus, `list.highlightForeground` focus, `list.errorForeground` status.error, `list.warningForeground` status.warning, `list.dropBackground` selection, `tree.indentGuidesStroke` border |
| activity bar | `activityBar.background` panel, `activityBar.foreground` text_bright, `activityBar.inactiveForeground` text_muted, `activityBar.border` border, `activityBar.activeBorder` focus, `activityBarBadge.background` focus, `activityBarBadge.foreground` background |
| side bar | `sideBar.background` panel, `sideBar.foreground` text, `sideBar.border` border, `sideBarTitle.foreground` text_bright, `sideBarSectionHeader.background` panel, `sideBarSectionHeader.foreground` text_bright, `sideBarSectionHeader.border` border |
| tabs, breadcrumbs | `editorGroup.border` border, `editorGroupHeader.tabsBackground` panel, `editorGroupHeader.tabsBorder` border, `tab.activeBackground` background, `tab.activeForeground` text_bright, `tab.activeBorderTop` focus, `tab.inactiveBackground` panel, `tab.inactiveForeground` text_muted, `tab.border` border, `tab.hoverBackground` line_highlight, `tab.unfocusedActiveForeground` text, `tab.activeModifiedBorder` diff.modified, `breadcrumb.foreground` text_muted, `breadcrumb.focusForeground`/`breadcrumb.activeSelectionForeground` text_bright, `breadcrumbPicker.background` panel |
| editor | `editor.background` background, `editor.foreground` text, `editorCursor.foreground` text_bright, `editor.lineHighlightBackground`/`editor.lineHighlightBorder` line_highlight, `editor.selectionBackground` selection, `editor.inactiveSelectionBackground` selection@99, `editor.selectionHighlightBackground` focus@26, `editor.wordHighlightBackground` focus@26, `editor.wordHighlightStrongBackground` focus@40, `editor.findMatchBackground` status.warning@66, `editor.findMatchHighlightBackground` status.warning@33, `editor.findRangeHighlightBackground` line_highlight, `editor.hoverHighlightBackground` focus@26, `editor.rangeHighlightBackground` line_highlight, `editorLineNumber.foreground` text_muted, `editorLineNumber.activeForeground` text_bright, `editorWhitespace.foreground` invisible, `editorIndentGuide.background1` border, `editorIndentGuide.activeBackground1` text_muted, `editorRuler.foreground` border, `editorBracketMatch.background` selection, `editorBracketMatch.border` text_muted, `editorBracketHighlight.foreground1`–`6` text_muted, `editorBracketHighlight.unexpectedBracket.foreground` status.error, `editorLink.activeForeground` link, `editorCodeLens.foreground` text_muted, `editorInlayHint.foreground` text_muted, `editorInlayHint.background` line_highlight, `editorError.foreground` status.error, `editorWarning.foreground` status.warning, `editorInfo.foreground` focus, `editorStickyScroll.background` background, `editorStickyScrollHover.background` line_highlight |
| gutter, overview ruler, minimap | `editorGutter.background` background, `editorGutter.{added,modified,deleted}Background` diff.added/modified/deleted, `editorOverviewRuler.border` border, `editorOverviewRuler.{error,warning}Foreground` status.error/warning, `editorOverviewRuler.{added,modified,deleted}Foreground` diff.*, `minimap.background` background, `minimap.selectionHighlight` selection, `minimap.findMatchHighlight` status.warning, `minimap.errorHighlight` status.error, `minimap.warningHighlight` status.warning, `minimapGutter.{added,modified,deleted}Background` diff.* |
| widgets, peek | `editorWidget.background` panel, `editorWidget.border` border, `editorSuggestWidget.background` panel, `editorSuggestWidget.border` border, `editorSuggestWidget.selectedBackground` selection, `editorSuggestWidget.highlightForeground` focus, `editorHoverWidget.background` panel, `editorHoverWidget.border` border, `peekView.border` focus, `peekViewEditor.background`/`peekViewResult.background`/`peekViewTitle.background` panel, `peekViewResult.selectionBackground` selection, `peekViewEditor.matchHighlightBackground`/`peekViewResult.matchHighlightBackground` status.warning@33 |
| diff editor | `diffEditor.insertedTextBackground` diff.added@26, `diffEditor.removedTextBackground` diff.deleted@26, `diffEditor.insertedLineBackground` diff.added@14, `diffEditor.removedLineBackground` diff.deleted@14, `diffEditor.border` border |
| panel | `panel.background` background, `panel.border` border, `panelTitle.activeForeground` text_bright, `panelTitle.inactiveForeground` text_muted, `panelTitle.activeBorder` focus |
| status bar | `statusBar.background` panel, `statusBar.foreground` text_muted, `statusBar.border` border, `statusBar.debuggingBackground` selection, `statusBar.debuggingForeground` text_bright, `statusBar.noFolderBackground` panel, `statusBarItem.remoteBackground` focus, `statusBarItem.remoteForeground` background, `statusBarItem.hoverBackground` line_highlight |
| title bar, menus, command centre | `titleBar.activeBackground`/`titleBar.inactiveBackground` panel, `titleBar.activeForeground` text, `titleBar.inactiveForeground` text_muted, `titleBar.border` border, `menu.background` panel, `menu.foreground` text, `menu.selectionBackground` selection, `menu.selectionForeground` text_bright, `menu.separatorBackground` border, `menu.border` border, `commandCenter.background` background, `commandCenter.border` border, `commandCenter.foreground` text |
| quick input, notifications | `quickInput.background` panel, `quickInput.foreground` text, `quickInputList.focusBackground` selection, `pickerGroup.foreground` focus, `pickerGroup.border` border, `notifications.background` panel, `notifications.foreground` text, `notifications.border` border, `notificationCenterHeader.background` panel, `notificationToast.border` border, `notificationsErrorIcon.foreground` status.error, `notificationsWarningIcon.foreground` status.warning, `notificationsInfoIcon.foreground` focus |
| terminal | `terminal.background` background, `terminal.foreground` text, `terminalCursor.foreground` text_bright, `terminal.selectionBackground` selection, and the 16 `terminal.ansi*` keys from `palette.ansi` in slot order 0–15: `ansiBlack`, `ansiRed`, `ansiGreen`, `ansiYellow`, `ansiBlue`, `ansiMagenta`, `ansiCyan`, `ansiWhite`, `ansiBrightBlack`, `ansiBrightRed`, `ansiBrightGreen`, `ansiBrightYellow`, `ansiBrightBlue`, `ansiBrightMagenta`, `ansiBrightCyan`, `ansiBrightWhite` |
| git | `gitDecoration.{added,untracked}ResourceForeground` diff.added, `gitDecoration.modifiedResourceForeground` diff.modified, `gitDecoration.deletedResourceForeground` diff.deleted, `gitDecoration.conflictingResourceForeground` diff.conflict, `gitDecoration.ignoredResourceForeground` text_muted |
| other | `debugToolBar.background` panel, `settings.headerForeground` text_bright, `settings.modifiedItemIndicator` diff.modified, `keybindingLabel.background` line_highlight, `keybindingLabel.foreground` text, `keybindingLabel.border`/`keybindingLabel.bottomBorder` border |

Leave out `merge.*` (VS Code's defaults are fine); add it to "Considered, not added".

**Token rules.** `TOKEN_RULES` is a tuple of (name, scopes, role, font style or `None`). `None`
means the role's palette style (`""` when it has none); markup rules state their own. Scopes
come from `penumbra.py` `TOKEN_RULES` plus the dotfiles' VS Code `textMateRules`. Each rule's
`scope` is one comma-joined string, and no scope appears in two rules (a test helper relies on it).

| Name | Scopes | Role | Style |
|---|---|---|---|
| Comments | comment, punctuation.definition.comment | syntax.comment | |
| Keywords | keyword, storage.type, storage.modifier | syntax.keyword | |
| Word operators | keyword.operator.logical.python, keyword.operator.word, keyword.operator.new, keyword.operator.expression, keyword.operator.wordlike, keyword.operator.instanceof | syntax.keyword | |
| Operators | keyword.operator, punctuation.separator.key-value | syntax.operator | |
| Escapes and regular expressions | constant.character.escape, string.regexp, constant.other.placeholder, punctuation.definition.template-expression | syntax.operator | |
| Functions | entity.name.function, support.function, variable.function, meta.function-call.generic, meta.decorator | syntax.function | |
| Types | entity.name.type, entity.name.class, entity.name.namespace, support.type, support.class, entity.other.inherited-class, storage.type.primitive | syntax.type | |
| Plain variables | variable, support.variable | ui.text | |
| Members and parameters | variable.parameter, variable.other.member, variable.other.property, variable.other.object.property, variable.language, support.variable.property | syntax.variable | |
| Tags and keys | entity.name.tag, support.type.property-name, meta.mapping.key string, meta.object-literal.key, punctuation.definition.list.begin.markdown | syntax.variable | |
| Strings | string, constant.other.symbol, markup.inline.raw, markup.raw | syntax.string | |
| Constants | constant, support.constant, variable.other.constant, variable.other.enummember, entity.other.attribute-name | syntax.constant | |
| Headings | markup.heading, entity.name.section, meta.diff.header, meta.diff.range | syntax.function | bold |
| Bold | markup.bold | syntax.type | bold |
| Italic | markup.italic | syntax.keyword | italic |
| Quotes | markup.quote | syntax.comment | |
| Links | markup.underline.link, string.other.link, meta.link | ui.link | |
| Inserted | markup.inserted | diff.added | |
| Deleted | markup.deleted | diff.deleted | |
| Changed | markup.changed | diff.modified | |
| Invalid | invalid | status.error | underline |

TextMate selectors match by prefix, so `constant` also covers `constant.language` and
`constant.character`, and `support.constant` covers `support.constant.property-value`; the more
specific escape rule still wins for `constant.character.escape`. Don't add those scopes again.

`ui.text` for plain variables matches the current overrides (`"variables": corona`): only
members, parameters and keys are red. Diff headers lose bold if that looks wrong in the preview;
then give them their own rule.

**Semantic tokens** (`semanticTokenColors`, each value `{"foreground": hex}` plus `"italic": true`
when the role is italic):

- syntax.type: `namespace`, `class`, `enum`, `interface`, `struct`, `type`, `typeParameter`
- syntax.function: `function`, `method`, `macro`, `decorator`
- syntax.variable: `parameter`, `property`
- syntax.constant: `enumMember`, `number`
- ui.text: `variable`
- syntax.keyword: `keyword`
- syntax.string: `string`
- syntax.operator: `regexp`, `operator`
- syntax.comment: `comment`

Tests (`tests/test_vscode.py`, using the real palette through `parse_palette`):

- every hex in the theme is a palette hex, optionally with alpha (regex over the theme's `repr`);
- parametrized key → expected hex: `editor.background` #1D1D26, `editor.foreground` #C1C3D0,
  `sideBar.background` #15151E, `editor.selectionBackground` #3B3B4F, `focusBorder` #80ACF8,
  `gitDecoration.deletedResourceForeground` #F37574, `editorWarning.foreground` #EACB72;
- `terminal.ansiBlack` and `terminal.ansiBrightBlack` are #31313F and #838595;
- `name` and `type` come from the palette: with `appearance = "light"` and another `name`, the
  theme has that name and `type` "light";
- parametrized scope → expected hex for the 8 syntax roles (`comment`, `keyword`,
  `keyword.operator`, `entity.name.function`, `entity.name.type`, `variable.parameter`, `string`,
  `constant`), through a helper that finds the one rule containing the scope;
- `comment` and `keyword` rules are italic;
- with `"syntax.keyword" = "italic"` removed from the palette text, the keyword rule's
  `fontStyle` is `""` (proves styles come from the palette);
- `semanticHighlighting` is true (its own test);
- `semanticTokenColors["parameter"] == {"foreground": "#F37574"}`.

### 5. Generator and stale check, test-first

`src/penumbra/generate.py`:

- `outputs(root: Path) -> dict[Path, bytes]`: parses every `root / "palettes" / "*.toml"` and returns the
  relative path → content of every generated file. In Phase 1:
  - `vscode/themes/penumbra-color-theme.json` (`json.dumps(..., indent=2)` plus a newline);
  - `vscode/icon.png` (below).
- `write_outputs(root)` writes them and creates directories as needed. `stale_outputs(root) -> list[Path]`
  lists the paths whose file is missing or differs.
- `main()` (argparse, no options) writes the files and prints each written path. `just generate`
  runs `uv run python -m penumbra.generate`.

The icon (`icon.py`, `icon_png(palette) -> bytes`, drawn from `penumbra.toml`) is a
256×256 RGBA PNG (the manifest asks for at least 128×128, 256×256 for Retina screens) drawn with
the standard library (`zlib`, `struct`). It's generated because its colours
come from the palette. Geometry, centred at (128, 128), with r the distance from the centre:

1. Fill: `ui.panel`, opaque, square corners. The Marketplace rounds them.
2. Glow: `ui.text_muted`, alpha falling linearly from 0.45 at r = 80 to 0 at r = 120.
3. Ring: `ui.text_bright`, opaque, between r = 74 and r = 82.
4. Disc: `ui.panel` for r < 74, covering the ring's inside.
5. Anti-aliasing: blend every edge over 1 px, using the pixel centre's distance (x + 0.5, y + 0.5).
6. Two small accents, like the explainer page's eclipse: a `syntax.variable` dot (r = 8) at
   (190, 66) and a `syntax.keyword` dot (r = 5) at (208, 92), both drawn last.

Write the PNG with zlib level 9 and no ancillary chunks (no time or text chunks), so the output
is byte-for-byte deterministic.

Tests (`tests/test_generate.py`):

- `stale_outputs` on a `tmp_path` copy of `palettes/` with nothing written lists every output;
- after `write_outputs(tmp_path)` it returns `[]`;
- after changing one byte of the theme file it lists exactly that file;
- the committed outputs are current: `stale_outputs(REPO_ROOT) == []`. This is the CI stale
  check, run by `just check` through pytest;
- the icon starts with the PNG signature and its IHDR says 256×256.

### 6. `vscode/` (hand-written files)

- `package.json`:
  - `name` "penumbra", `displayName` "Penumbra Theme" (the Marketplace has a "Penumbra"), `description`, `version` "0.1.0",
    `publisher` "slamamba" (`sanlamamba` was taken; the Marketplace never lets it change), `license` "MIT";
  - `repository` `https://github.com/sanlamamba/penumbra`, `engines.vscode` "^1.85.0",
    `categories` ["Themes"], `keywords` ["theme", "dark", "dark theme", "color theme"], `icon` "icon.png";
  - `contributes.themes`: one entry with label "Penumbra", `uiTheme` "vs-dark",
    `path` "./themes/penumbra-color-theme.json".
- `README.md`: the Marketplace page. Covers what the theme is, the one-meaning-per-colour
  principle, install from the Marketplace or Open VSX ("coming soon" until Phase 2), a font with
  italics, and a link to the repo. No screenshots until step 7.
- `CHANGELOG.md`: "## 0.1.0 — Unreleased" with one line: the first version.

### 7. Preview

Show the user how to load it unpacked, but let them run it. Themes are UI extensions: in a WSL
window VS Code runs them on the Windows side (docs: Remote Development, WSL), so copy `vscode/`
to `%USERPROFILE%\.vscode\extensions\slamamba.penumbra-theme-0.1.0` (for example
`cp -r vscode "$(wslpath "$(cmd.exe /c 'echo %USERPROFILE%' | tr -d '\r')")/.vscode/extensions/slamamba.penumbra-theme-0.1.0"`),
reload the window and pick "Penumbra". Copy again after each `just generate`. Check scopes
with "Developer: Inspect Editor Tokens and Scopes". Screenshots of Python, TypeScript and Markdown
files go in `assets/` once the user is happy.

### 8. Docs touch-ups

- `docs/architecture.md`:
  - VS Code's changelog is `vscode/CHANGELOG.md`, because the Marketplace shows that file;
  - `ports.toml` and the `build` group arrive with the first non-VS Code port;
  - the stale check is a pytest test.
- `docs/palette.md`: replace the draft role table with the final list above, and note why there is
  no punctuation role.
- `docs/releasing.md`: the VS Code release is the manual workflow of step 10, which creates the
  tag; the Marketplace publishes through Trusted Publishing (OIDC, no `VSCE_PAT`) and Open VSX
  with the `OVSX_PAT` secret; add the one-time store setup (Marketplace publisher and Trusted
  Publishing policy; Eclipse account, Open VSX Publisher Agreement and namespace).
- `TODO.md`: decision 12 becomes "CI on pushes only checks; a manually run release workflow tags
  and releases a port" (changed on purpose by the author, 2026-11-29); Phase 2's secrets item
  becomes the store setup above; tick the Phase 1 items that landed.

### 9. Packaging (after the author approves the preview)

1. Install Node LTS for the user (v26 "Lithium" on 2026-11-29): the official tarball from
   nodejs.org, checked against `SHASUMS256.txt`, unpacked under `~/.local/lib/nodejs` with
   `node`, `npm` and `npx` linked into `~/.local/bin`. Needs the user's approval (writes outside
   the sandbox).
2. Pin `@vscode/vsce` and `ovsx` to their current versions (`npm view <pkg> version`) in one
   place: a `package` recipe in the justfile,
   `cd vscode && npx --yes @vscode/vsce@4.1.1 package --out ../dist/` (after `mkdir -p dist`;
   `ovsx` is 1.4.0). Confirm every flag with
   `npx @vscode/vsce@X.Y.Z package --help` (and `publish --help`, `npx ovsx@X.Y.Z publish --help`)
   before using it; nothing here is taken from memory.
3. `just package`, then `unzip -l dist/penumbra-theme-0.1.0.vsix`: the archive holds only
   `package.json`, `README.md`, `CHANGELOG.md`, `icon.png`, the theme JSON and VSIX metadata.
   Decided with the author: `generate.py` copies the root `LICENSE` to `vscode/LICENSE`, and
   `package.json` has a `files` allowlist, so `vsce` packages with no warnings.
4. Optional second preview: `code --install-extension dist/penumbra-theme-0.1.0.vsix`.

### 10. Release workflow (written, not run)

`.github/workflows/release-vscode.yml`, started by hand (`workflow_dispatch`, no inputs):
releases are rare, so nothing publishes on push. Action pins follow `ci.yml` (full SHA plus
version comment); look each SHA up, never guess it.

1. Read the version from `vscode/package.json`; fail if the tag `vscode-v<version>` already
   exists, or if `vscode/CHANGELOG.md` has no `## <version>` section.
2. `uv sync --locked`, `just check`, `just package`.
3. Publish to the Marketplace: `npx @vscode/vsce@X.Y.Z publish --oidc` with the packaged file
   (flag confirmed in step 9), job permission `id-token: write`.
4. Publish to Open VSX: `npx ovsx@1.4.0 publish --packagePath <vsix> --pat "$OVSX_PAT"` (the
   author chose a token secret for Open VSX on 2026-11-29; trusted publishing there was unverified).
5. Last, so a failed publish leaves no tag: `gh release create vscode-v<version> <vsix>
   --target "$GITHUB_SHA" --notes-file <that changelog section>`, which creates the tag
   (`contents: write`).

Permissions are per job and minimal. Before it can run, the author does Phase 2's store setup;
the Trusted Publishing policy names `release-vscode.yml` as the workflow.

## Verification before reporting done

Run each and report its real result:

- `uv run pytest`;
- `just check` (ruff format check, ruff, mypy, basedpyright, pytest with coverage);
- `uv run python -m penumbra.generate` twice: the second run changes nothing, so the
  output is deterministic;
- `python3 -m json.tool vscode/package.json` and the theme JSON both parse;
- a scan for absolute home paths and emails in every file (`grep -rnE '/home/|@[a-z0-9-]+\.[a-z]{2,}'`,
  excluding `.venv` and `.git`).

After step 9: `just package` and the `.vsix` listing. After step 10: the workflow validates with
`uvx check-jsonschema --builtin-schema vendor.github-workflows .github/workflows/*.yml`.

Then have the `reviewer` subagent check the diff against this plan, because it adds files and layers.

## Out of scope

Committing, pushing, creating the GitHub repo, running the release workflow, publishing, any
other port, Jinja2, `ports.toml`, and any change to the dotfiles.

## Considered, not added

- Structural validation of the palette files: it's a repo-owned file.
- Merge-conflict colours (`merge.*`).
- `galleryBanner` in `package.json`: it would be a hex value outside the palette.
- Sharing the token rules with the future bat/tmTheme port: move them to a shared module when
  that second user exists.
