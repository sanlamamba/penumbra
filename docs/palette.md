# Palette

Each theme variant is one self-contained file in `palettes/`, named by its slug
(`palettes/penumbra.toml`). Every file defines the same roles, so a meaning never changes
between variants; only the hex values do. A file starts with two keys:

- `name`: the theme's display name, such as `"Penumbra"`;
- `appearance`: `"dark"` or `"light"`; ports use it for the theme type (VS Code `type`, `uiTheme`).

Then three layers. Only the first contains hex values.

1. **`[colors]`**: the 18 named colours, from umbra (darkest) to photosphere (brightest), then the
   seven accents. Every variant's colours are on the generated
   [variants page](../palettes/README.md).
2. **`[roles]`**: what each thing on screen is, pointing at a colour name. Templates use roles only.
3. **`[styles]`**: font styles per role: `syntax.comment` and `syntax.keyword` are italic.

## Roles

Every palette file defines exactly these 25 roles (`ROLES` in `palette.py`). A role is added when
a port needs it, never ahead. Colours below are Penumbra's.

| Group | Role → colour |
|---|---|
| `ui` | `background` penumbra, `panel` umbra, `line_highlight` twilight, `border` limb, `selection` antumbra, `invisible` dust, `text_muted` haze, `text` corona, `text_bright` photosphere, `focus` sky, `link` diamond |
| `syntax` | `comment` earthshine, `keyword` prominence, `operator` diamond, `function` sky, `type` gold, `variable` chromosphere, `string` aurora, `constant` horizon |
| `diff` | `added` aurora, `deleted` chromosphere, `modified` gold, `conflict` horizon |
| `status` | `error` chromosphere, `warning` gold |
| `terminal.ansi` | `0`–`15`: shadowband, chromosphere, aurora, gold, sky, prominence, diamond, corona, then haze and the same six accents, photosphere |

There is no `syntax.punctuation`: dust is 2.9:1 on the background and would break the 6:1 rule.
Whitespace uses `ui.invisible`; punctuation stays in `ui.text`.

One colour may serve several roles, but always with the same meaning: chromosphere is a variable,
a deleted line and an error; never a string.

## Rules

`palette.py` refuses a palette file that breaks any of these; each file is checked against its own
`ui.background`, so the same rules hold for a light variant. The rules are written as scenarios
in `tests/features/` (`consistency.feature`, `legibility.feature`), and one scenario checks every
file in `palettes/`.

- `appearance` is `dark` or `light`;
- every colour is a `#RRGGBB` hex value (uppercase);
- every role is defined, no unknown role is, and each points at a defined colour;
- `terminal.ansi` has exactly 16 entries, each a defined colour;
- every colour is used by a role or an ANSI slot;
- styles are `italic`, `bold` or `underline`, on known roles;
- `ui.text` is at least 9:1 on `ui.background`;
- every `syntax.*` role is at least 6:1 on `ui.background`, `syntax.comment` at least 5:1
  (WCAG 2 contrast);
- no two distinct `syntax.*` colours are closer than 10 in OKLab ΔE.

## Changing a colour

1. Edit the hex in `[colors]` (or point a role at another colour).
2. `just generate`, then `just check`.
3. Release every port whose output changed (see [releasing.md](releasing.md)); a colour change
   usually touches all of them.

## Adding a variant

1. Copy a palette file to `palettes/<slug>.toml`, then change its `name`, `appearance` and hex
   values.
2. `just generate` writes its VS Code theme, swatches, code legend and section on the variants
   page; add it to `contributes.themes` in `vscode/package.json`. `just check` must pass.
3. The main README's Variants section shows at most two legends side by side; the rest are on
   the variants page. To feature the new one, add or swap in `assets/legend/<slug>.svg` there.
