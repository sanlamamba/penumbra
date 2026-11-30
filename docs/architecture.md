# Architecture

## Layout

```
README.md                 screenshot, featured variants' code legends, install steps per tool
LICENSE
themes/<tool>/            what people download: generated, committed, never edited by hand
vscode/                   the VS Code extension; themes/*.json and LICENSE are generated, icon.png
                          is hand-made (ASSETS.md)
assets/                   hand-made: logo.svg, the brand set in brand/ and the screenshots
                          (ASSETS.md); generated: the swatches in palette/<slug>/ and the code
                          legends in legend/<slug>.svg

palettes/family.toml      what every variant shares: colour names, roles, styles, terminal
palettes/variants/<slug>.toml  one per variant: its name, appearance and hex values
palettes/README.md        the variants page, generated: every variant's legend and colours
ports.toml                each port's version (arrives with the first port other than VS Code)
changelogs/<port>.md      one changelog per port (VS Code's is vscode/CHANGELOG.md, which the
                          Marketplace shows)
templates/<tool>/         generator sources, same folder names as themes/
src/penumbra/             the generator
tests/
pyproject.toml justfile .github/
```

Above the gap is what visitors use; below it is how those files are made. A visitor looks for
their tool's name, so `themes/` is flat by tool. Each port is versioned and released on its own
(see [releasing.md](releasing.md)); only ports listed in `ports.toml` are generated.

## Naming

- Folders under `themes/` and `templates/` use the tool's own name in lowercase with hyphens
  (`windows-terminal`, `zsh-syntax-highlighting`).
- Every generated file is `<slug>.<ext>`, one per palette file (`penumbra.<ext>`), unless
  the tool requires another name (VS Code: `vscode/themes/<slug>-color-theme.json`).
- Each `themes/<tool>/README.md` holds the install steps, a one-line download command and the
  port's version. It is generated too, from `templates/<tool>/README.md.j2`.

## Generator

`src/penumbra/`:

- `palette.py` loads `palettes/`: it merges `family.toml` with each variant, checks the rules in
  [palette.md](palette.md) and exposes each variant's name, appearance, colours and roles. A variant that
  breaks a rule generates nothing.
- `legibility.py` holds the WCAG contrast, ΔE and colour-blind safety rules, the same for every
  variant; `colour.py` the colour science they use (WCAG 2 contrast ratio, OKLab distance,
  colour-blindness simulation).
- `vscode.py` builds the VS Code colour theme from a palette's roles; `swatch.py` draws the
  colour swatches, with `raster.py`'s antialiased drawing and PNG encoding.
- `legend.py` draws each variant's code legend as SVG, and `variants.py` writes the variants
  page from every palette.
- `formats/` holds code for formats a text template can't express: the tmTheme and iTerm2 plists
  and the binary-archived Terminal.app profile.
- `generate.py` renders, for every variant, every `templates/<tool>/` (Jinja2) or `formats/`
  module into `themes/<tool>/` and the VS Code theme JSON into `vscode/themes/`.

Templates see roles only, never colour names or hex values; a test enforces it.

`just generate` rewrites every output. `just check` runs ruff, mypy, basedpyright and pytest; one
test regenerates everything in memory and fails if a committed output differs.

## Dependencies

Nothing Python ships: releases contain only theme files and the VS Code extension.

- `build` group: Jinja2, for the generator (arrives with the first text template).
- `dev` group: the test, lint and type-check tools (pytest with pytest-bdd, ruff, mypy,
  basedpyright, mutmut).
- `vsce` and `ovsx` package and publish the extension.

## CI

- Pushes and pull requests: `just check`.
- A release is started by hand and creates its own `<port>-vX.Y.Z` tag; see
  [releasing.md](releasing.md).
