# TODO

The plan for turning the theme in the author's dotfiles into this repo. Tick items as they land.

## Decisions

Settled on 2026-11-29. Change one only on purpose, and update this list when you do.

| # | Decision | Why |
|---|---|---|
| 1 | Name **Penumbra**, slug `penumbra` (repo, files, Python package); the extension is `penumbra-theme`, ID `slamamba.penumbra-theme`, listed as **Penumbra Theme**, because the Marketplace already has an extension named `penumbra` and one displayed as "Penumbra"; the theme picker still shows "Penumbra" (changed on purpose 2026-11-29, before the first release; was: Penumbra Eclipse, `penumbra-eclipse`). | The author's choice; the publisher prefix keeps the extension ID unique. The READMEs carry no "not related to nealmckee/penumbra" line: public copy says only what users need (changed on purpose 2026-11-29). |
| 2 | Public repo under the author's GitHub account, MIT licence. | It's a theme for others to use. |
| 3 | One repo, files grouped by tool in `themes/<port>/`, generated and committed. | Visitors look for their tool's name (Tokyo Night's layout); one repo is manageable alone, unlike one repo per tool (Catppuccin, Dracula). |
| 4 | Every port generated from `palettes/`; no generated file is edited by hand; CI fails on stale output. The logo, the extension icon and the brand set are hand-made ([ASSETS.md](ASSETS.md)); the screenshots, variant cards and variants page are rendered by `just assets`, and CI checks them against `assets/rendered.json` (changed on purpose 2026-11-30). | One colour change updates every tool. |
| 5 | Colours (only place with hex, in each variant), roles (`ui.*`, `syntax.*`, `diff.*`, `status.*`), styles and terminal mappings (in the family); see decision 15 for the files. Ports use roles only. | One meaning per colour, enforced by the tooling. |
| 6 | The palette loader enforces the contrast, ΔE and ANSI rules. | The theme's promises stay true. |
| 7 | **Every port has its own version**, tag (`<port>-vX.Y.Z`), changelog and release. The palette itself is not versioned. | Each port grows on its own. |
| 8 | **The first release is VS Code only.** Windows Terminal, Ptyxis, zsh-syntax-highlighting and bat come next; iTerm2 and Terminal.app when the author moves to a Mac; then the rest, one at a time (changed on purpose 2026-11-30; was: iTerm2, bat and zsh-syntax-highlighting next). | Ship one port well before widening. |
| 9 | VS Code ships as an extension on the Marketplace and Open VSX. | How VS Code users install themes. |
| 10 | Configs that hold users' own settings (lazygit, lazydocker, Powerlevel10k) ship as snippets, not whole files. | Users paste the colours into their config. |
| 11 | Python generator with uv; test and lint tools in a `dev` group; build-only tools (Jinja2, once a text template needs it) in a `build` group; no Python ships. | Keep what users download free of build tooling. |
| 12 | CI on pushes only checks; a release workflow, started by hand, tags and releases a port (changed on purpose 2026-11-29; was: pushing a tag releases). | Nothing publishes by accident; releases are rare. |
| 13 | The dotfiles install pinned releases checked by sha256 (or the extension, for VS Code), not a git submodule. | The dotfiles test exactly what users get. |
| 14 | The website comes after the first releases. | Ship the theme first. |
| 15 | Penumbra is a family of eight variants: Penumbra (default), Midnight, Clear, Dusk, Rose (dark); Light, Blush, Paper (light). What they share (colour names, roles, styles, terminal mappings) is in `palettes/family.toml`; each variant, `palettes/variants/<slug>.toml`, holds its name, appearance and hex values, and points a role elsewhere only for a reason it exists for. Every port writes one file per variant; one VS Code extension ships them all. Added 2026-11-29; family layout and the seven variants 2026-11-30. | New variants without code changes; shared parts can't drift apart; one install, picked in the theme picker. |
| 16 | Every variant also meets six readability rules (muted text, diff, status and links 4.5:1; text 7:1 and syntax 4.5:1 on the current line; text 4.5:1 on the selection; added/deleted and error/warning ΔE 15 apart), and a variant that claims colour-blind safety passes the simulation check. Added 2026-11-30. | WCAG is the core: every surface people read on stays readable, in every variant. |

## Phase 0: dotfiles

- [x] Regenerate the dotfiles' stale `Penumbra.tmTheme` (bat and Codex copies) and
      `Penumbra.itermcolors` after the latest `scripts/penumbra.py` edits.
- [x] Commit the Nord → Penumbra switch, without the VS Code work or the `.gitignore` change
      (`2fa8782`).

## Phase 1: repo, palette and the VS Code theme

Build plan: [docs/plans/phase-1-vscode.md](docs/plans/phase-1-vscode.md).

- [x] `git init`; start `pyproject.toml`, `justfile`, CI and pre-commit config from the dotfiles'
      `templates/python`.
- [x] `LICENSE` (MIT).
- [x] `palettes/penumbra.toml`: colours, roles, styles (role list settled in [docs/palette.md](docs/palette.md)).
- [x] Tests first, then `palette.py`: palette rules (missing role, unknown colour, contrast, ΔE,
      ANSI count).
- [x] Tests first, then the VS Code generator: workbench colours from `ui.*`, `diff.*`,
      `status.*` and `ansi.*`; TextMate token rules and semantic token colours from `syntax.*`.
      Start from the colour overrides in the dotfiles' VS Code settings.
- [x] `vscode/`: `package.json`, README, `CHANGELOG.md`, icon.
- [x] `just generate`, and a stale-output check in `just check`.
- [x] Preview it in VS Code locally.
- [x] Author: the logo, icon and screenshots in [ASSETS.md](ASSETS.md).
- [x] CI runs `just check` on pushes and pull requests.

## Phase 2: first release

- [x] Author: the one-time store setup in [docs/releasing.md](docs/releasing.md) (Marketplace
      publisher and Trusted Publishing policy; Eclipse account, Open VSX agreement and namespace).
- [x] Author: create the public GitHub repo and push.
- [x] Release the first VS Code version with the release workflow (Phase 1, step 10):
      `vscode-v0.1.0`, `slamamba.penumbra-theme` on the Marketplace and Open VSX (2026-11-29).

## Phase 3: dotfiles switch-over for VS Code

- [x] Add the extension to `vscode-extensions.txt` and set `workbench.colorTheme`; drop the
      colour overrides from the dotfiles' VS Code settings.
- [x] Point the dotfiles README and CLAUDE.md theme sections at this repo.
- [ ] `just check` and `just e2e` pass. `just check` passed 2026-11-29; `just e2e` not run yet
      (no Docker in that session).

## Phase 4: eight variants

Build plan: [docs/plans/phase-4-variants.md](docs/plans/phase-4-variants.md).

- [x] Penumbra as a family of eight variants with stricter readability rules, released as
      `vscode-v0.2.0` (2026-11-30).

## Later: more ports, one at a time

Each follows [docs/adding-a-port.md](docs/adding-a-port.md), gets its own 0.1.0 release, then
replaces its file in the dotfiles, which pin its zip with `fetch_verified`.

- [ ] Next: Windows Terminal, Ptyxis, zsh-syntax-highlighting, bat (also Codex).
- [ ] macOS, when the author moves to a Mac: iTerm2, Terminal.app.
- [ ] Terminals: Ghostty, kitty, WezTerm, Alacritty.
- [ ] CLI: delta, Vim, btop, eza, fzf.
- [ ] Claude Code: one custom theme per variant (`~/.claude/themes/<slug>.json`: `name`, `base`
      and `overrides` from `ui.*`, `diff.*` and `status.*`; format read from Claude Code 2.1.332,
      check its docs first). Until then its `dark-ansi` theme takes the terminal's Penumbra colours.
- [ ] Snippets: lazygit, lazydocker, Powerlevel10k.
- [ ] Website on GitHub Pages (the design from the explainer page).
- [ ] Palette exports for designers (JSON, CSS, GIMP), if asked for.

## Review later

Raised while building; nothing changes until the author decides.

- [ ] A French `description` for the extension inside VS Code: `"description": "%description%"`
      with `package.nls.json` and `package.nls.fr.json`, both added to `files`. The stores
      always show the English text; only French VS Code users see it.
- [ ] VS Code's theme colour reference says `editor.findRangeHighlightBackground` and
      `editor.rangeHighlightBackground` "must not be opaque so as not to hide underlying
      decorations". The theme sets both to an opaque `ui.line_highlight`. Option: an alpha, e.g.
      `ui.selection@66`.
- [ ] `just mutate` leaves 25 mutants alive (checked 2026-11-30). 20 no real input can kill:
      `<` → `<=` at a threshold (5: hex colours never land exactly on 9:1, ΔE 10 or an sRGB
      cutoff), `encoding="utf-8"` → `"UTF-8"`/`None` (4), `zip(strict=…)` variants (6: the rows
      and the 16 ANSI slots always match), the `colour_blind_safe` default → `None`/omitted (2:
      both falsy), `hex[5:7]` → `hex[5:8]` (1), a token rule's `"name"` key (2: VS Code doesn't
      colour by it). 5 only change how `just generate` formats or reports files, which
      `tests/repo/` catches in `just check`: the theme JSON's `indent` and trailing newline (4),
      `write_outputs`' returned paths (1). Option: `# pragma: no mutate` on those lines (a
      suppression, so the author decides).
