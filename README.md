# Penumbra

A dark theme for reading code, named for the light at an eclipse's edge. Every colour has one
meaning everywhere: sky blue is a function in your editor, your diff, your shell and your git log.

![Penumbra in VS Code](assets/vscode-python.png)

> **Status:** VS Code is released; the other ports are being moved here from the author's
> dotfiles, one at a time (see [TODO.md](TODO.md)).

Not related to [Penumbra](https://github.com/nealmckee/penumbra) by Neal McKee.

## Ports

Pick your tool, open its folder, follow its README. Every file in `themes/` is generated from
[`palettes/`](palettes/); never edit them by hand.

| Tool | Folder |
|---|---|
| VS Code | [`vscode/`](vscode/): install **Penumbra Theme** from the [Marketplace](https://marketplace.visualstudio.com/items?itemName=slamamba.penumbra-theme) or [Open VSX](https://open-vsx.org/extension/slamamba/penumbra-theme) |

Coming next, one at a time: iTerm2, bat (also Codex, Sublime Text), zsh-syntax-highlighting,
Windows Terminal, Terminal.app, Ghostty, kitty, WezTerm, Alacritty, delta, Vim, btop, eza, fzf,
and snippets for lazygit, lazydocker and Powerlevel10k.

Italics need a font that has them (JetBrains Mono, Cascadia Code, Fira Code iScript…).

## Releases

Every port has its own version and its own release on the [Releases](../../releases) page, tagged
`<port>-vX.Y.Z` (such as `vscode-v0.1.0`). VS Code's changes are in
[`vscode/CHANGELOG.md`](vscode/CHANGELOG.md).

## Palette

| Name | Colour | Meaning |
|---|---|---|
| umbra | `#15151E` | side panels and bars |
| penumbra | `#1D1D26` | background |
| twilight | `#252530` | current line |
| shadowband | `#31313F` | ANSI black |
| limb | `#363645` | borders |
| antumbra | `#3B3B4F` | selection |
| dust | `#616270` | invisibles |
| haze | `#838595` | muted text, line numbers |
| earthshine | `#918CB8` | comments |
| corona | `#C1C3D0` | text |
| photosphere | `#E3E4EC` | bright text, cursor |
| chromosphere | `#F37574` | parameters, properties, keys, deleted, errors |
| horizon | `#F09C5B` | numbers, constants, conflicts |
| gold | `#EACB72` | types, modified |
| aurora | `#8CCB6A` | strings, added |
| diamond | `#62CBD0` | operators, escapes, links |
| sky | `#80ACF8` | functions, focus, directories |
| prominence | `#E28AD8` | keywords, branches |

Text is 9.5:1 on the background, every syntax colour at least 6:1, comments 5.3:1, and no two
syntax colours are closer than 10 (OKLab ΔE), so small tokens stay distinct. Comments and keywords
are italic. Details in [docs/palette.md](docs/palette.md).

## Contributing

How the generator works and how to add a port: [docs/](docs/). Inspired by Atom's One Dark.

## Licence

[MIT](LICENSE)
