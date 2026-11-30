# Assets

Renders the pictures of the theme from its own palettes, with the same fonts, highlighter and
window style:

- **screenshots**: `assets/vscode-python.png`, `vscode-typescript.png`, `vscode-markdown.png`;
- **variants**: a card per variant in `assets/variants/<slug>.png` (code, what each colour means,
  the whole palette), and the variants page, `palettes/README.md`.

The colours go through the same code that writes the VS Code theme, so every image shows exactly
what the extension ships. The logo, icon and brand set are hand-made (`ASSETS.md`); this tool
doesn't touch them. Nothing in the theme generator depends on it.

## Run

From the repo root:

```bash
uv run --project extras/assets playwright install --with-deps chromium-headless-shell  # once
just assets                                   # screenshots and variants
just assets variants                          # only the cards and the variants page
just assets screenshots --variant all         # the screenshots in every variant (<name>-<slug>.png)
just assets screenshots --only vscode-python --scale 2   # one screenshot at 2560 by 1600
just assets --keep-html                       # also save each page's HTML in extras/assets/build/
```

Run it after changing a colour or adding a variant. Besides the images it writes
`assets/rendered.json`, a fingerprint of each image's page; CI and the release compare it with
the palettes and fail on a stale image, without needing a browser.

## Layout

| Path | What it holds |
|---|---|
| `main.py` | the command: picks what to render and where it goes |
| `colours.py` | a variant's colours as CSS variables, and which VS Code colour each part uses |
| `page.py` | the whole page: inlined fonts and icons, CSS variables, scripts |
| `render.py` | headless Chromium, through Playwright, photographs the page |
| `rendered.py` | which images are kept in the repo, where they go, and `assets/rendered.json` |
| `settings.py` | fonts, sizes, the default variant |
| `templates/` | shared CSS, the syntax highlighter and the script that draws code |
| `resources/` | the code samples, fonts and vendored icons, with their licences |
| `screenshots/` | `scenes.py` (what each screenshot shows), `window.py` (the VS Code window), `markup.py` (terminal colour tags), `vscode.css` |
| `variants/` | `cards.py` (one card), `readme.py` (the variants page), `card.css` |
| `tests/` | the tool's tests |

## Changing things

| To change | Edit |
|---|---|
| a colour | the repo's `palettes/`, then `just generate` and `just assets` |
| which VS Code colour a part of the window uses | `WORKBENCH` in `colours.py` |
| what a screenshot shows | `screenshots/scenes.py` |
| the code on the cards, or what their legend names | `SNIPPET` and `MEANINGS` in `variants/cards.py` |
| the code or terminal text | `resources/samples/` |
| fonts and sizes | `settings.py` |

## Good to know

The images are rendered, not captured. The syntax highlighter in `templates/highlight.js` follows
simplified rules rather than VS Code's TextMate grammars, so look the images over before they go
on the Marketplace.

## Checks

The tool follows the theme's lint rules and has its own tests. From this folder:

```bash
uv run ruff format --check && uv run ruff check && uv run mypy && uv run pytest
```

## Licences

Martian Mono and Geist: SIL Open Font License 1.1. Codicons (`resources/vendor/codicon.ttf`):
CC BY 4.0, © Microsoft. File icons (`resources/vendor/icons/`): Material Icon Theme, MIT.
marked: MIT.
