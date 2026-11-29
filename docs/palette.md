# Palette

Each theme variant is one self-contained file in `palettes/`, named by its slug
(`palettes/penumbra-eclipse.toml`). Every file defines the same roles, so a meaning never changes
between variants; only the hex values do. A file starts with two keys:

- `name`: the theme's display name, such as `"Penumbra Eclipse"`;
- `appearance`: `"dark"` or `"light"`; ports use it for the theme type (VS Code `type`, `uiTheme`).

Then three layers. Only the first contains hex values.

1. **`[colors]`**: the 18 named colours, from umbra (darkest) to photosphere (brightest), then the
   seven accents. The table is in the [main README](../README.md#palette).
2. **`[roles]`**: what each thing on screen is, pointing at a colour name. Templates use roles only.
3. **`[styles]`**: font styles per role: `syntax.comment` and `syntax.keyword` are italic.

## Roles

Draft; Phase 1 settles the final list against the existing ports.

| Group | Role → colour |
|---|---|
| `ui` | `background` penumbra, `panel` umbra, `line_highlight` twilight, `border` limb, `selection` antumbra, `text` corona, `text_bright` photosphere, `text_muted` haze, `line_number` haze, `cursor` photosphere, `invisible` dust, `focus` sky |
| `syntax` | `comment` earthshine, `keyword` prominence, `operator` diamond, `function` sky, `type` gold, `variable` chromosphere, `string` aurora, `constant` horizon, `escape` diamond, `punctuation` dust, `tag` chromosphere, `attribute` horizon, `key` chromosphere, `heading` sky, `link` diamond |
| `diff` | `added` aurora, `deleted` chromosphere, `modified` gold, `conflict` horizon, `header` sky |
| `status` | `error` chromosphere, `directory` sky, `branch` prominence |
| `ansi` | `0`–`15`: shadowband, chromosphere, aurora, gold, sky, prominence, diamond, corona, then haze and the same six accents, photosphere |

One colour may serve several roles, but always with the same meaning: chromosphere is a variable,
a deleted line and an error; never a string.

## Rules

`palette.py` refuses a palette file that breaks any of these; each file is checked against its own
`ui.background`, so the same rules hold for a light variant:

- `appearance` is `dark` or `light`;

- every role points at a defined colour, and every colour is used by a role;
- `ui.text` is at least 9:1 on `ui.background`;
- every `syntax.*` role is at least 6:1 on `ui.background`, `syntax.comment` at least 5:1
  (WCAG 2 contrast);
- no two distinct `syntax.*` colours are closer than 10 in OKLab ΔE;
- `ansi` has exactly 16 entries.

## Changing a colour

1. Edit the hex in `[colors]` (or point a role at another colour).
2. `just generate`, then `just check`.
3. Release every port whose output changed (see [releasing.md](releasing.md)); a colour change
   usually touches all of them.
