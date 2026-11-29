# Architecture

## Layout

```
README.md                 screenshot and the tool → folder table
LICENSE
themes/<tool>/            what people download: generated, committed, never edited by hand
vscode/                   the VS Code extension; themes/*.json inside it are generated
assets/                   screenshots used by the READMEs

palettes/<slug>.toml      one per theme variant: colours → roles → styles, the source of truth
ports.toml                each port's version
changelogs/<port>.md      one changelog per port
templates/<tool>/         generator sources, same folder names as themes/
src/penumbra_eclipse/     the generator
tests/
pyproject.toml justfile .github/
```

Above the gap is what visitors use; below it is how those files are made. A visitor looks for
their tool's name, so `themes/` is flat by tool. Each port is versioned and released on its own
(see [releasing.md](releasing.md)); only ports listed in `ports.toml` are generated.

## Naming

- Folders under `themes/` and `templates/` use the tool's own name in lowercase with hyphens
  (`windows-terminal`, `zsh-syntax-highlighting`).
- Every generated file is `<slug>.<ext>`, one per palette file (`penumbra-eclipse.<ext>`), unless
  the tool requires another name (VS Code: `vscode/themes/<slug>-color-theme.json`).
- Each `themes/<tool>/README.md` holds the install steps, a one-line download command and the
  port's version. It is generated too, from `templates/<tool>/README.md.j2`.

## Generator

`src/penumbra_eclipse/`:

- `palette.py` parses one palette file, checks the rules in [palette.md](palette.md) and exposes
  its name, appearance and roles. A palette that breaks a rule generates nothing.
- `legibility.py` holds the WCAG contrast and ΔE rules, the same for every variant;
  `colour.py` the colour science they use (WCAG 2 contrast ratio, OKLab distance).
- `formats/` holds code for formats a text template can't express: the tmTheme and iTerm2 plists
  and the binary-archived Terminal.app profile.
- `generate.py` renders, for every palette file, every `templates/<tool>/` (Jinja2) or `formats/`
  module into `themes/<tool>/` and the VS Code theme JSON into `vscode/themes/`.

Templates see roles only, never colour names or hex values; a test enforces it.

`just generate` rewrites every output. `just check` regenerates into a temporary folder and fails
if anything differs from what is committed, then runs ruff, mypy, basedpyright and pytest.

## Dependencies

Nothing Python ships: releases contain only theme files and the VS Code extension.

- `build` group: Jinja2, for the generator.
- `dev` group: pytest, ruff, mypy, basedpyright.
- Only the release workflow uses `vsce` and `ovsx`, to package and publish the extension.

## CI

- Pushes and pull requests: `just check`.
- A `<port>-vX.Y.Z` tag: the release workflow in [releasing.md](releasing.md).
