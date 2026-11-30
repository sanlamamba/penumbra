# Phase 4 plan: eight theme variants

> **Done** 2026-11-30: released as `vscode-v0.2.0`. Kept as the record of how Phase 4 was built.

Ship Penumbra as a family of eight variants, each meeting stronger readability rules, in the VS
Code extension's 0.2.0 release. The colours are settled: they are the drafts in
[docs/design/variants.md](../design/variants.md), adopted unchanged by the author on 2026-11-29.

## Goal

`palettes/` describes one theme family: what every variant shares is written once, and each
variant file holds only its name, appearance and colours, plus any deliberate exception. The
loader enforces the existing rules, six new readability rules and, for variants that claim it,
colour-blind safety. VS Code 0.2.0 ships all eight variants in its theme picker.

| Slug | Name | Appearance | Exception to the family |
|---|---|---|---|
| `penumbra` | Penumbra | dark | none; unchanged, the default |
| `penumbra-midnight` | Penumbra Midnight | dark | none |
| `penumbra-clear` | Penumbra Clear | dark | `diff.added` is sky; colour-blind safe |
| `penumbra-dusk` | Penumbra Dusk | dark | none |
| `penumbra-rose` | Penumbra Rose | dark | none |
| `penumbra-light` | Penumbra Light | light | none (light terminal mapping comes from the family) |
| `penumbra-blush` | Penumbra Blush | light | none |
| `penumbra-paper` | Penumbra Paper | light | none |

## Concerns

1. **The author's uncommitted work** changes `palette.py`, `generate.py` and the tests (swatches,
   legend, variants page). This plan builds on it. Commit it first, so each change reviews on
   its own.
2. **Colour names on light variants.** All variants reuse the 18 names, each keeping its job, so
   umbra is always the panel. On light variants the names no longer run from dark to light, and
   `docs/palette.md` says they do; that sentence changes.
3. **Clear's additions are blue,** the function colour, because blue against red survives all
   three colour-vision deficiencies. Kept as designed.
4. **The VS Code find-match highlight** puts text at 1.6–2.1:1 on every dark variant, Penumbra
   included. It's a port fix with its own patch release, not part of this plan.

## Structure

```
palettes/
  family.toml            what every variant shares: colour names, roles, styles, terminal mappings
  variants/<slug>.toml   one per variant: name, appearance, [colors], optional exceptions
```

`family.toml`:

```toml
# What every Penumbra variant shares. A variant file gives its name, appearance and the hex value
# of every colour below; it may override single roles or claim colour-blind safety. Rules are in
# docs/palette.md.

colours = ["umbra", "penumbra", ..., "prominence"]      # the 18 names every variant defines

[roles.ui]       # role → colour name, exactly today's penumbra.toml roles
[roles.syntax]
[roles.diff]
[roles.status]

[styles]
"syntax.comment" = "italic"
"syntax.keyword" = "italic"

[terminal]
dark = ["shadowband", "chromosphere", ..., "photosphere"]   # today's order
light = ["corona", "chromosphere", ..., "shadowband"]       # black is the text colour, white the lightest grey
```

`variants/penumbra-clear.toml`, the only variant with exceptions:

```toml
name = "Penumbra Clear"
appearance = "dark"
colour_blind_safe = true

[colors]
umbra = "#15151E"
# ... all 18

[roles.diff]
added = "sky"   # blue against red stays apart under every colour-vision deficiency
```

Why this shape: the roles, styles and terminal mappings are identical in all eight drafts except
for Clear's one role and the light terminal mapping, so writing them eight times would let them
drift apart. One subfolder keeps the generator's glob simple, with no file to skip by name.

## Rules (`docs/palette.md` § Rules; `tests/features/`)

Existing, unchanged: text ≥ 9:1, syntax ≥ 6:1, comment ≥ 5:1, syntax colours ΔE ≥ 10 apart,
structure rules.

New, for every variant (all eight pass; margins in the design report):

| Rule | Message on failure |
|---|---|
| `ui.text_muted` ≥ 4.5:1 on `ui.background` | `role 'ui.text_muted' contrast 4.10:1 is below 4.5:1` |
| `ui.text` ≥ 7:1 on `ui.line_highlight` | `role 'ui.text' contrast 6.20:1 on ui.line_highlight is below 7:1` |
| every `syntax.*` ≥ 4.5:1 on `ui.line_highlight` | same shape, per role |
| `ui.text` ≥ 4.5:1 on `ui.selection` | same shape |
| `diff.*`, `status.*`, `ui.link` ≥ 4.5:1 on `ui.background` | `role 'diff.deleted' contrast ...` |
| ΔE(`diff.added`, `diff.deleted`) ≥ 15, ΔE(`status.error`, `status.warning`) ≥ 15 | `'diff.added' and 'diff.deleted' are only ΔE 9.0 apart, below 15` |

Colour-blind safety, only where a variant sets `colour_blind_safe = true` (Clear): under
simulated protanopia, deuteranopia and tritanopia (Machado, Oliveira & Fernandes 2009, severity
1.0, linear RGB), the two pairs above stay ≥ 15 and distinct syntax colours ≥ 6 apart. Message:
`under deuteranopia, syntax colours 'aurora' and 'horizon' are only ΔE 2.1 apart, below 6`.

Structure rules for the new layout: a variant must define exactly the family's colours (`missing
colours: …` / `unknown colours: …`); an override must name a known role and colour (existing
messages); `appearance` picks the terminal mapping.

## Steps (four commits, each with `just check` green)

### 1. `refactor`: family and variants, Penumbra only

Characterization first: the committed outputs test already proves the refactor changes nothing,
because every generated file (theme JSON, icon, swatches, legend, variants page) must stay
byte-identical.

- `palettes/family.toml` from today's `penumbra.toml`; `palettes/variants/penumbra.toml` with
  name, appearance and `[colors]`.
- `palette.py`: `parse_palette(text, family)` merges the family with the variant (roles updated by
  overrides, terminal by appearance), then runs the same checks. The `Palette` API that ports see
  is unchanged.
- `generate.py`: reads `family.toml` once and globs `palettes/variants/*.toml`.
- Tests and BDD steps read the two files. Role steps edit the family text; colour steps edit the
  variant text. New consistency scenarios: missing colour, unknown colour, override of an
  unknown role.

### 2. `feat`: the six readability rules and colour-blind safety, test-first

- Red first: one `legibility.feature` scenario per new rule, each breaking just that rule on
  Penumbra, plus Clear scenarios for colour-blind safety. Watch them fail.
- `colour.py`: `simulate(hex, deficiency)` with the Machado matrices, and a test with a value
  worked out by hand from the matrix.
- `legibility.py`: the new checks, with the thresholds as named constants next to the existing
  ones.

### 3. `feat`: the seven new variants

- The seven drafts move into `palettes/variants/`, cut down to name, appearance, `[colors]` and
  Clear's exception. A one-off script checks that each still resolves to exactly the draft's
  roles and terminal colours before the drafts are deleted.
- `just generate` writes eight theme JSONs and everything else per variant.
- `vscode/package.json`: eight `contributes.themes` entries (the manifest test requires it);
  `vscode/CHANGELOG.md` gets 0.2.0 "Seven new variants: …"; the version becomes 0.2.0.
- Docs: `docs/palette.md` (family and variants, colour names on light variants, the full rules
  list), `docs/architecture.md` (layout), `docs/adding-a-port.md` (one output per variant),
  README (the variants listed), `vscode/README.md` (the variants listed); TODO.md decision 15
  updated, plus decision 16 (the six rules, and colour-blind safety on request); commit
  `docs/design/variants.md` as the design record.

### 4. `release`: VS Code 0.2.0

As [docs/releasing.md](../releasing.md) says, the release commit moves the changelog's
"Unreleased" entries under `## 0.2.0 — <date>` and bumps `vscode/package.json` to 0.2.0. Then run
the release workflow on `main`, and check both stores and the GitHub release.

## Verification

`just check`; `just generate` twice with no diff; the one-off draft equivalence check; `just
package` lists eight theme JSONs; `just mutate` on `legibility.py` and `colour.py`; the
`reviewer` subagent on the diff of steps 1–3 (new layer of rules, changed data format).

## Out of scope

The find-match highlight fix, ports other than VS Code, per-variant icons, real screenshots,
colour-blind safety for variants other than Clear.

## Open questions

1. **Layout:** `palettes/family.toml` and `palettes/variants/` (recommended), or one file with a
   `[variants.<slug>]` table each? One file is a single place to look, but it grows to about
   200 lines, and a variant can no longer be added by dropping in a file.
2. Can your uncommitted work (swatches, legend, variants page) be committed before step 1?
