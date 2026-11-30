<div align="center">

<img src="assets/logo.svg" alt="Penumbra" width="720">

**A theme for reading code, in eight dark and light variants.**<br>
Named for the soft light at an eclipse's edge.

[![Install for VS Code](https://img.shields.io/badge/VS_Code-Install-80ACF8?style=for-the-badge&labelColor=1D1D26)](https://marketplace.visualstudio.com/items?itemName=slamamba.penumbra-theme)
[![Get it on Open VSX](https://img.shields.io/badge/Open_VSX-Install-8CCB6A?style=for-the-badge&labelColor=1D1D26)](https://open-vsx.org/extension/slamamba/penumbra-theme)

<img src="assets/vscode-python.png" alt="Penumbra in VS Code, editing Python" width="860">

</div>

## Why Penumbra

| One colour, one meaning | Readable for hours | Distinct at a glance |
|:--|:--|:--|
| Sky blue is always a function, gold a type, green a string, pink a keyword: in your code, your diffs and your terminal. | In every variant, text is at least 9:1 on the background, every syntax colour 6:1 and comments 5:1 (WCAG 2). | No two syntax colours are closer than 10 in OKLab ΔE, so short tokens never blur together. |

## Variants

<img src="assets/legend/penumbra.svg" alt="Penumbra: a highlighted code sample with each syntax colour labelled" width="49%"> <img src="assets/legend/penumbra-light.svg" alt="Penumbra Light: the same code sample on a light background" width="49%">

Eight variants: **Penumbra** (the default), **Midnight**, **Clear** (colour-blind safe), **Dusk** and
**Rose** are dark; **Light**, **Blush** and **Paper** are light.
Every variant, with all its colours and hex values: [palettes/](palettes/README.md).

## Install

### VS Code

1. Open the Extensions view (<kbd>Ctrl</kbd> <kbd>Shift</kbd> <kbd>X</kbd>, or
   <kbd>⌘</kbd> <kbd>Shift</kbd> <kbd>X</kbd> on macOS) and install **Penumbra Theme**.
2. Open the theme picker (<kbd>Ctrl</kbd> <kbd>K</kbd> then <kbd>Ctrl</kbd> <kbd>T</kbd>, or
   <kbd>⌘</kbd> <kbd>K</kbd> then <kbd>⌘</kbd> <kbd>T</kbd>) and choose **Penumbra** or one of its variants.

### VSCodium, Cursor and other Open VSX editors

Install **Penumbra Theme** from [Open VSX](https://open-vsx.org/extension/slamamba/penumbra-theme),
then choose **Penumbra** in the theme picker.

### Fonts

Comments and keywords are italic. They look best in a font with a true italic, such as
[JetBrains Mono](https://www.jetbrains.com/lp/mono/),
[Cascadia Code](https://github.com/microsoft/cascadia-code) or
[Fira Code iScript](https://github.com/kencrocken/FiraCodeiScript).

## More tools

iTerm2, bat and zsh-syntax-highlighting are next, then more terminals and command-line tools,
all from the same palette. Watch this repository for releases to hear when they land.

## Contributing

Found a token in the wrong colour? [Open an issue](https://github.com/sanlamamba/penumbra/issues).
Every theme file is generated from [`palettes/`](palettes/) (`family.toml` and one file per variant); the
[docs](docs/) explain how, and how to add a tool.

<div align="center">
<br>
<sub><a href="LICENSE">MIT licence</a> · Made by <a href="https://github.com/sanlamamba">sanlamamba</a></sub>
</div>
