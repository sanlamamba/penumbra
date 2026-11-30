# Palette

Penumbra is a family of variants. What every variant shares is written once, in
`palettes/family.toml`; each variant is a small file in `palettes/variants/`, named by its slug
(`palettes/variants/penumbra.toml`). The roles are the same in every variant, so a meaning never
changes between variants; only the hex values do.

`family.toml` holds:

1. **`colours`**: the 18 colour names every variant gives a hex value. Each name keeps its job in
   every variant (umbra is always the panel, sky always the function blue), so on a light variant
   the names no longer run from dark to bright.
2. **`[roles]`**: what each thing on screen is, pointing at a colour name. Ports use roles only.
3. **`[styles]`**: font styles per role: `syntax.comment` and `syntax.keyword` are italic.
4. **`[terminal]`**: the 16 ANSI slots per appearance, `dark` and `light`.

A variant file holds:

- `name`: the theme's display name, such as `"Penumbra"`;
- `appearance`: `"dark"` or `"light"`; ports use it for the theme type (VS Code `type`, `uiTheme`),
  and it picks the terminal mapping;
- `colour_blind_safe = true`, only on a variant that promises it (Clear);
- **`[colors]`**: the hex value of every family colour, and the only place hex values appear;
- optionally `[roles.<group>]` tables that point single roles at another of its colours (Clear
  points `diff.added` at sky).

Every variant's colours are on the generated [variants page](../palettes/README.md).

## Roles

The family defines exactly these 25 roles (`ROLES` in `palette.py`). A role is added when
a port needs it, never ahead. Colours below are Penumbra's.

| Group | Role → colour |
|---|---|
| `ui` | `background` penumbra, `panel` umbra, `line_highlight` twilight, `border` limb, `selection` antumbra, `invisible` dust, `text_muted` haze, `text` corona, `text_bright` photosphere, `focus` sky, `link` diamond |
| `syntax` | `comment` earthshine, `keyword` prominence, `operator` diamond, `function` sky, `type` gold, `variable` chromosphere, `string` aurora, `constant` horizon |
| `diff` | `added` aurora, `deleted` chromosphere, `modified` gold, `conflict` horizon |
| `status` | `error` chromosphere, `warning` gold |
| `terminal.dark` | `0`–`15`: shadowband, chromosphere, aurora, gold, sky, prominence, diamond, corona, then haze and the same six accents, photosphere |
| `terminal.light` | `0`–`15`: corona (black is the text colour), the six accents, dust, then haze, the six accents, shadowband |

There is no `syntax.punctuation`: dust is 2.9:1 on the background and would break the 6:1 rule.
Whitespace uses `ui.invisible`; punctuation stays in `ui.text`.

One colour may serve several roles, but always with the same meaning: chromosphere is a variable,
a deleted line and an error; never a string.

## Rules

`palette.py` refuses a variant that breaks any of these; each variant is measured against its own
surfaces, so the same rules hold for a light variant. The rules are written as scenarios in
`tests/features/` (`consistency.feature`, `legibility.feature`), and one scenario checks every
file in `palettes/variants/`.

Consistency:

- `appearance` is `dark` or `light`;
- a variant gives a `#RRGGBB` hex value (uppercase) to every family colour, and to no other;
- every role is defined, no unknown role is, and each points at a defined colour, overrides
  included;
- each terminal mapping has exactly 16 entries, each a defined colour;
- every colour is used by a role or an ANSI slot;
- styles are `italic`, `bold` or `underline`, on known roles.

Legibility (WCAG 2 contrast; distances in OKLab ΔE × 100):

| What | Minimum |
|---|---|
| `ui.text` on `ui.background` | 9:1 |
| every `syntax.*` on `ui.background` (`syntax.comment`: 5:1) | 6:1 |
| `ui.text_muted`, `ui.link`, `diff.*`, `status.*` on `ui.background` | 4.5:1 |
| `ui.text` on `ui.line_highlight` | 7:1 |
| every `syntax.*` on `ui.line_highlight` | 4.5:1 |
| `ui.text` on `ui.selection` | 4.5:1 |
| distinct `syntax.*` colours apart | ΔE 10 |
| `diff.added` and `diff.deleted`; `status.error` and `status.warning` apart | ΔE 15 |

Colour-blind safety, only for a variant with `colour_blind_safe = true`: under protanopia,
deuteranopia and tritanopia, simulated with the Machado, Oliveira & Fernandes (2009) matrices at
full severity, the two pairs stay ΔE 15 apart and distinct syntax colours ΔE 6. The design
report, [docs/design/variants.md](design/variants.md), has every variant's measured margins.

## Changing a colour

1. Edit the hex in the variant's `[colors]` (or, in `family.toml`, point a role at another
   colour, which changes every variant).
2. `just generate`, `just assets` (screenshots and variant cards), then `just check`.
3. Release every port whose output changed (see [releasing.md](releasing.md)); a colour change
   usually touches all of them.

## Adding a variant

1. Copy a file in `palettes/variants/` to `<slug>.toml`, then change its `name`, `appearance` and
   hex values. Point a role elsewhere only for a reason the variant exists for.
2. `just generate` writes its VS Code theme; add it to `contributes.themes` in
   `vscode/package.json`. `just assets variants` renders its card and its section on the variants
   page. `just check` must pass.
3. The main README's Variants section shows two cards; the rest are on the variants page. To
   feature the new one, swap in `assets/variants/<slug>.png` there.
