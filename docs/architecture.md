# Architecture

## Layout

```
README.md                 screenshot, two variant cards, install steps per tool
LICENSE
vscode/                   the VS Code extension; themes/*.json and LICENSE are generated, icon.png
                          is hand-made (ASSETS.md)
assets/                   hand-made: logo.svg and the brand set in brand/ (ASSETS.md); rendered by
                          `just assets`: the screenshots and the variant cards in variants/

palettes/family.toml      what every variant shares: colour names, roles, styles, terminal
palettes/variants/<slug>.toml  one per variant: its name, appearance and hex values
palettes/README.md        the variants page, rendered by `just assets`: every variant's card
src/penumbra/             the generator
extras/assets/            renders the screenshots and variant cards (its own README)
tests/                    behaviour tests; tests/repo/ checks that committed files agree (outputs,
                          READMEs, manifest), and `just mutate` skips it
docs/                     these docs, the build plans and the variants' design report
pyproject.toml justfile .github/
```

Above the gap is what visitors use; below it is how those files are made.

The first port other than VS Code adds:

```
themes/<tool>/            what people download: generated, committed, never edited by hand
ports.toml                each port's version
changelogs/<port>.md      one changelog per port (VS Code's stays vscode/CHANGELOG.md, which the
                          Marketplace shows)
templates/<tool>/         generator sources, same folder names as themes/
```

A visitor looks for their tool's name, so `themes/` is flat by tool. Each port is versioned and
released on its own (see [releasing.md](releasing.md)); only ports listed in `ports.toml` are
generated.

## Naming

- Folders under `themes/` and `templates/` use the tool's own name in lowercase with hyphens
  (`windows-terminal`, `zsh-syntax-highlighting`).
- Every generated file is `<slug>.<ext>`, one per variant (`penumbra.<ext>`), unless the tool
  requires another name (VS Code: `vscode/themes/<slug>-color-theme.json`).
- Each `themes/<tool>/README.md` holds the install steps, a one-line download command and the
  port's version. It is generated too, from `templates/<tool>/README.md.j2`.

## Generator

`src/penumbra/`:

- `palette.py` loads `palettes/`: it merges `family.toml` with each variant, checks the rules in
  [palette.md](palette.md) and exposes each variant's name, appearance, colours and roles. A
  variant that breaks a rule generates nothing.
- `legibility.py` holds the WCAG contrast, ΔE and colour-blind safety rules, the same for every
  variant; `colour.py` the colour science they use (WCAG 2 contrast ratio, OKLab distance,
  colour-blindness simulation).
- `vscode.py` builds the VS Code colour theme from a palette's roles; a test checks it uses no
  colour outside the palette.
- `generate.py` writes, for every variant, the VS Code theme JSON into `vscode/themes/`.

With the first other port, `generate.py` also renders every `templates/<tool>/` (Jinja2) into
`themes/<tool>/`, and `formats/` holds code for the formats a text template can't express (the
tmTheme and iTerm2 plists, the binary-archived Terminal.app profile). Templates see roles only,
never colour names or hex values.

`just generate` rewrites every output. `just check` runs ruff, mypy, basedpyright and pytest; one
test regenerates everything in memory and fails if a committed output differs. The images
`just assets` renders can't be compared byte for byte across machines, so `assets/rendered.json`
records what each was rendered from, and the asset tool's tests compare that instead.

## Dependencies

Nothing Python ships: releases contain only theme files and the VS Code extension.

- `dev` group: the test, lint and type-check tools (pytest with pytest-bdd, ruff, mypy,
  basedpyright, mutmut).
- A `build` group with Jinja2 arrives with the first text template.
- `vsce` and `ovsx` package and publish the extension.
- `extras/assets/` is its own uv project (Playwright); nothing else depends on it.

## CI

- Pushes and pull requests: `just check`, then the asset tool's tests, which fail if a
  screenshot or variant card is stale (they need no browser).
- A release is started by hand and creates its own `<port>-vX.Y.Z` tag; see
  [releasing.md](releasing.md).
