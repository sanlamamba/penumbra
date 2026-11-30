# Assets

The images the theme's pages show. The logo and icon are hand-made, with a designer; the
screenshots are rendered from the palettes by `just assets`. Tick items as they land.

## Logo and icon

- [x] Logo: `assets/logo.svg`, at the top of the main README. The rest of the brand set
      (lockups, mark, icons 16–1024 px, favicons) is in `assets/brand/`.
- [x] VS Code extension icon: `vscode/icon.png`, 256×256, used by the Marketplace and Open VSX
      (ships in `vscode-v0.3.0`).

## Screenshots

- [x] VS Code: real screenshots in `assets/` (`vscode-python.png`, `vscode-typescript.png`,
      `vscode-markdown.png`), rendered from the palettes by `just assets`
      ([extras/assets](extras/assets/README.md)); the main README shows the Python one, the store
      page all three.
- [x] Release `vscode-v0.3.0`, so the stores show the icon, the logo and the screenshots.
- [ ] GitHub social preview: 1280×640, uploaded in the repo's settings, not committed.
- [ ] Each new port: `assets/<tool>.png`, taken with the tool itself when the port lands
      ([docs/adding-a-port.md](docs/adding-a-port.md), step 6). Next: iTerm2, bat,
      zsh-syntax-highlighting.
