# Phase 3 plan: dotfiles switch-over for VS Code

> **Done** 2026-11-29 except `just e2e` (no Docker): dotfiles commits `057793e`, `2b4a661` and
> `cdb01a2`. Kept as the record of how Phase 3 was built.

Build plan for the agent implementing Phase 3 of [TODO.md](../../TODO.md). Read TODO.md and the
dotfiles' `CLAUDE.md` first. The decisions below were settled with the author on 2026-11-29; don't
re-ask them. Follow the author's global working agreement: minimal diff, no commits without
showing the staged files and message and waiting for approval.

## Goal

The dotfiles (`~/projects/backups`) get VS Code's Penumbra only from the released extension
`slamamba.penumbra-theme` and carry no VS Code colour config of their own. The uncommitted work
there lands as three reviewed commits. Only VS Code changes: every other tool keeps its colours
from the dotfiles until its own port is released (decisions 8 and 13).

## Starting state

Most of the switch is already in the dotfiles' working tree, uncommitted:

- `stow/vscode/.vscode-remote/data/Machine/settings.json`: colour overrides removed,
  `"workbench.colorTheme": "Penumbra"`, plus new editor tooling settings (formatters, watcher
  excludes, error lens).
- `vscode-extensions.txt` (new) lists `slamamba.penumbra-theme`; `install/vscode.sh` (new)
  installs that list with `code`; the `install.sh` usage comment mentions `vscode`.
- `README.md`: a new "VS Code" section, and the Theme section's VS Code bullet points at the
  extension and github.com/sanlamamba/penumbra.
- `templates/{python,go}/.vscode/` (new): `extensions.json` recommends `sanlamamba.penumbra-theme`
  (wrong ID; removed in step 1); go also has `settings.json`.
- `templates/python/pyproject.toml`: an unrelated mypy `mypy_path` fix.
- `.gitignore`: a broken line `./.claude*/*` (gitignore patterns can't start with `./`).
- `CLAUDE.md` (untracked): already describes the extension. **Leave it untracked.**

## Environment facts (verified 2026-11-29)

- The files `scripts/penumbra.py` generates (bat and Codex tmTheme, itermcolors, terminal) match
  the script, and its palette matches `palettes/penumbra.toml`. Phase 0's commit is `2fa8782`.
- The untracked, unreadable `.bashrc`, `.zshrc`, `.gitconfig`, `.idea`, `.mcp.json` etc. at the
  dotfiles root are Claude Code sandbox placeholders: never stage them.
- `install/dotfiles.sh` already stows the `vscode` package; `vscode` is not a default
  `install.sh` component, so `just e2e` doesn't exercise it.

## Steps

### 1. Templates

Remove `"sanlamamba.penumbra-theme"` from `templates/python/.vscode/extensions.json` and
`templates/go/.vscode/extensions.json`, and the trailing comma it leaves on the entry before. A
theme is the user's choice, not a project's; the author gets it from `vscode-extensions.txt`.

### 2. `.gitignore`

Replace `./.claude*/*` with `/.claude/` and end the file with a newline. It ignores only the
repo-root `.claude/`: `git check-ignore -v stow/claude/.claude/CLAUDE.md` must print nothing.

### 3. Leftovers

`git grep -n -i -e 'Dark Modern' -e colorCustomizations -e tokenColorCustomizations -e sanlamamba.penumbra-theme`
in the dotfiles must find nothing. Nothing else is deleted in this phase.

### 4. Verify

Report each command with its real result:

- `just check` in the dotfiles.
- `just e2e` if Docker is available; otherwise say it was skipped.
- If `code` is on PATH: `./install.sh vscode` installs `slamamba.penumbra-theme`, and a second
  run installs nothing.

### 5. Commits

Show staged files and message for each and wait for approval. Stage paths explicitly, never
`git add -A`.

1. `feat: install VS Code extensions and use the Penumbra theme extension`: `install.sh`,
   `install/vscode.sh`, `vscode-extensions.txt`,
   `stow/vscode/.vscode-remote/data/Machine/settings.json`, `README.md`,
   `templates/python/.vscode/`, `templates/go/.vscode/`.
2. `fix: point mypy at src in the Python template`: `templates/python/pyproject.toml`.
3. `chore: ignore the repo's own .claude folder`: `.gitignore`.

### 6. This repo's TODO.md

Tick both Phase 0 items (generated files are current; the commit is `2fa8782`) and the three
Phase 3 items once verified, and mark this plan done at the top like `phase-1-vscode.md`. Ask
before committing.

## Out of scope

- Any other port, `scripts/penumbra.py`, `terminals/` and the dotfiles README's Theme table: they
  stay until their ports are released.
- Pushing either repo.
