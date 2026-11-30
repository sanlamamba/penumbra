# Assets

The images the author makes by hand, with a designer. Tick items as they land.

## Logo and icon

- [x] Logo: `assets/logo.svg`, at the top of the main README. The rest of the brand set
      (lockups, mark, icons 16–1024 px, favicons) is in `assets/brand/`.
- [x] VS Code extension icon: a square PNG, at least 128×128 (256×256 today), used by the
      Marketplace and Open VSX. It replaces the generated `vscode/icon.png`: remove
      `src/penumbra/icon.py`, its entry in `generate.py` and its tests, mark the icon as hand-made
      in decision 4 of [TODO.md](TODO.md) and in [docs/architecture.md](docs/architecture.md),
      then release a VS Code patch so the stores show it.

## Screenshots

- [ ] VS Code: replace the 1280×800 placeholders in `assets/` (`vscode-python.png`,
      `vscode-typescript.png`, `vscode-markdown.png`) with real screenshots, then link them from
      `vscode/README.md` too (not before: that README is the Marketplace page) and release a VS
      Code patch.
- [ ] GitHub social preview: 1280×640, uploaded in the repo's settings, not committed.
- [ ] Each new port: `assets/<tool>.png`, taken with the tool itself when the port lands
      ([docs/adding-a-port.md](docs/adding-a-port.md), step 6). Next: iTerm2, bat,
      zsh-syntax-highlighting.
