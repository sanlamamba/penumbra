# Theme variants: design and measurements

How the seven variants beside `penumbra` (unchanged) were designed and measured, before they were
adopted unchanged on 2026-11-30 as `palettes/variants/<slug>.toml`. Every number below is computed
with `penumbra.colour.contrast_ratio` and `delta_e`; the loader now enforces the rules it
proposed (docs/palette.md § Rules).

## Summary and recommendations

All seven pass every existing rule (A) and every proposed rule (B1–B6). Penumbra Clear also passes
the colour-vision checks (C): under protanopia, deuteranopia and tritanopia, added/deleted stays at
ΔE ≥ 19.3, error/warning at ≥ 18.3, and the closest pair of syntax colours at ≥ 7.0 (Penumbra:
6.1, 14.1 and 2.1).

| Variant | Verdict | Weakest margin |
|---|---|---|
| Midnight | passes all | min syntax ΔE 11.55 (rule 10) |
| Clear | passes all, CVD included | text_muted 4.58 (4.5), inherited unchanged from Penumbra |
| Dusk | passes all | constant and variable 6.31 (6) |
| Rose | passes all | variable 6.30 (6) |
| Light | passes all | type 6.33 (6) |
| Blush | passes all | type and variable 6.31 (6) |
| Paper | passes all | error/warning ΔE 15.63 (15) |

Recommendations:

1. **Adopt rules B1–B6 as proposed.** Every variant passes with headroom; none had to bend for them.
   Add one more: **text on `status.warning` find-match highlight**. In VS Code, `ui.text` on
   `status.warning@66` is only 1.6–2.1:1 on every dark variant, Penumbra included (3.5–3.7 on the
   light ones). That is a port alpha, not a palette colour, so it belongs in the VS Code port
   (lower alpha, or a dark foreground), not in the palette rules.
2. **Ship Clear, and make the CVD check a rule for Clear only**, with the threshold at ΔE 6 for
   syntax pairs (reached with margin: 7.0) and 15 for added/deleted and error/warning. Do not apply
   it to the other variants: Penumbra itself scores 2.1 (aurora against horizon under
   deuteranopia), and fixing that would change the default.
3. **Ship Light and Paper; treat Blush and Rose as optional.** Blush's accents are within ΔE 1 of
   Light's (comment 2.1; only the background and neutrals differ), so it adds a mood, not a new reading
   experience. If the theme picker should stay short, drop Blush first. Rose is distinct and pretty,
   but a niche; keep it if you like it.

## Design principles and family resemblance

- **One meaning per hue, everywhere.** Each variant keeps Penumbra's role-to-hue map (function blue,
  type gold, string green, keyword pink, variable coral-red, constant orange, operator cyan, comment
  muted violet; diff added green / deleted red / modified gold / conflict orange; error red, warning
  gold). Only Clear changes one role: `diff.added` points at sky (blue). In OKLCH, accent hues stay
  within 8° of Penumbra's on Midnight, Clear and Rose; Dusk moves on purpose (keyword +19° to rose,
  cyan −18°, blue −11°, comment +30° to mauve); the light variants keep ±7° except orange, −17°
  (see Light).
- **Same 18 names in every file.** Each name keeps its job in every variant (umbra is always the
  panel, corona always the text, sky always the function blue), so `diff palettes/penumbra.toml
  palettes/penumbra-dusk.toml` shows only hex changes, and the README table's "Meaning" column holds
  for every variant. The one cost: on a light background the names no longer run dark to bright
  (photosphere, the "brightest", is the darkest text). `docs/palette.md` says "from umbra (darkest)
  to photosphere (brightest)"; that sentence would need "on dark variants" or "from background to
  bright text". Naming per variant would make each file read better alone but break the comparison
  and the shared table, so I'd keep the names.
- **Built from targets, not eyeballed.** Each colour is defined in OKLCH as hue, chroma and a WCAG
  contrast target against the variant's own background; lightness is solved to hit the target,
  out-of-gamut chroma is reduced. Accents were then tuned by a hill-climb that maximised the
  smallest syntax ΔE (and, for Clear, the simulated ΔE) while penalising hue drift, chroma drift and
  uneven lightness.
- **Neutral ladder mirrors Penumbra's.** Contrast against the background: panel ≈1.05–1.08,
  line highlight ≈1.09–1.12, ANSI black/white chip ≈1.25–1.40, border ≈1.35–1.50, selection
  ≈1.45–1.75, invisible ≈2.6–3.0, muted ≥4.8, comment ≥5.3, text ≥9.5, bright text ≥13. Dark
  variants put the panel darker than the background, as Penumbra does; light variants put it
  slightly darker too (grey sidebar beside a white page), which is what most light editor themes do.
- **Even accent lightness.** Within a variant the seven accents sit in a narrow OKLab L band
  (0.71–0.85 in Penumbra; 0.40–0.50 on the light variants), so no token shouts.

## Rule results

Values of every rule for every variant (Penumbra for reference). Bold marks a value within 6 % of
its threshold.

| Rule | Min | Penumbra | Midnight | Clear | Dusk | Rose | Light | Blush | Paper |
|---|---|---|---|---|---|---|---|---|---|
| A text on background | 9 | **9.54** | 13.02 | **9.54** | 9.87 | 9.86 | 11.04 | 11.01 | 10.53 |
| A syntax.comment on background | 5 | **5.29** | 6.64 | 5.33 | 5.44 | 5.41 | 5.62 | 5.62 | 5.61 |
| A syntax.constant on background | 6 | 7.65 | 9.09 | 8.34 | **6.31** | 7.34 | 8.53 | 8.55 | 8.56 |
| A syntax.function on background | 6 | 7.30 | 9.68 | 7.91 | 7.89 | 7.92 | 6.60 | 6.66 | 6.65 |
| A syntax.keyword on background | 6 | 7.05 | 9.01 | 7.30 | 8.71 | 7.09 | 6.73 | 6.70 | 6.94 |
| A syntax.operator on background | 6 | 8.74 | 11.52 | 10.55 | 10.58 | 8.85 | 6.43 | 6.41 | 6.48 |
| A syntax.string on background | 6 | 8.65 | 11.04 | 9.24 | 8.09 | 8.77 | 6.46 | 6.44 | 6.43 |
| A syntax.type on background | 6 | 10.58 | 13.04 | 11.91 | 10.13 | 10.66 | **6.33** | **6.31** | **6.32** |
| A syntax.variable on background | 6 | **6.06** | 7.79 | **6.25** | **6.31** | **6.30** | 6.38 | **6.31** | **6.31** |
| A min syntax ΔE | 10 | **10.41** | 11.55 | 11.64 | 11.51 | 11.51 | 10.98 | 10.77 | **10.52** |
| B1 text_muted on background | 4.5 | **4.58** | 5.60 | **4.58** | 4.80 | 4.81 | 4.95 | 4.91 | 4.91 |
| B2 text on line_highlight | 7 | 8.65 | 11.63 | 8.65 | 8.87 | 8.88 | 10.12 | 10.10 | 9.65 |
| B3 min syntax on line_highlight | 4.5 | 4.80 | 5.93 | 4.83 | 4.89 | 4.87 | 5.15 | 5.15 | 5.14 |
| B4 text on selection | 4.5 | 6.23 | 7.43 | 6.23 | 6.30 | 6.23 | 7.56 | 7.57 | 7.25 |
| B5 diff.added on background | 4.5 | 8.65 | 11.04 | 7.91 | 8.09 | 8.77 | 6.46 | 6.44 | 6.43 |
| B5 diff.conflict on background | 4.5 | 7.65 | 9.09 | 8.34 | 6.31 | 7.34 | 8.53 | 8.55 | 8.56 |
| B5 diff.deleted on background | 4.5 | 6.06 | 7.79 | 6.25 | 6.31 | 6.30 | 6.38 | 6.31 | 6.31 |
| B5 diff.modified on background | 4.5 | 10.58 | 13.04 | 11.91 | 10.13 | 10.66 | 6.33 | 6.31 | 6.32 |
| B5 status.error on background | 4.5 | 6.06 | 7.79 | 6.25 | 6.31 | 6.30 | 6.38 | 6.31 | 6.31 |
| B5 status.warning on background | 4.5 | 10.58 | 13.04 | 11.91 | 10.13 | 10.66 | 6.33 | 6.31 | 6.32 |
| B5 ui.link on background | 4.5 | 8.74 | 11.52 | 10.55 | 10.58 | 8.85 | 6.43 | 6.41 | 6.48 |
| B6 ΔE added/deleted | 15 | 25.95 | 27.11 | 24.83 | 22.62 | 25.54 | 30.41 | 29.61 | 25.71 |
| B6 ΔE error/warning | 15 | 20.94 | 21.32 | 23.82 | 18.39 | 20.80 | 17.28 | 16.52 | **15.63** |

| Highlight / info (not a rule) | Penumbra | Midnight | Clear | Dusk | Rose | Light | Blush | Paper |
|---|---|---|---|---|---|---|---|---|
| selection vs background | 1.53 | 1.75 | 1.53 | 1.57 | 1.58 | 1.46 | 1.45 | 1.45 |
| line_highlight vs background | 1.10 | 1.12 | 1.10 | 1.11 | 1.11 | 1.09 | 1.09 | 1.09 |
| panel vs background | 1.08 | 1.05 | 1.08 | 1.08 | 1.08 | 1.05 | 1.06 | 1.05 |
| border vs background | 1.41 | 1.50 | 1.41 | 1.43 | 1.43 | 1.35 | 1.36 | 1.36 |
| invisible vs background | 2.78 | 3.01 | 2.78 | 2.82 | 2.80 | 2.60 | 2.60 | 2.61 |
| background on focus (buttons, badges) | 7.30 | 9.68 | 7.91 | 7.89 | 7.92 | 6.60 | 6.66 | 6.65 |
| text_muted on panel (status bar) | 4.97 | 5.91 | 4.97 | 5.21 | 5.21 | 4.70 | 4.65 | 4.66 |
| text_bright on selection | 8.61 | 9.46 | 8.61 | 8.33 | 8.23 | 9.96 | 9.99 | 9.33 |
| accent OKLab L range | 0.71–0.85 | 0.74–0.87 | 0.72–0.89 | 0.71–0.84 | 0.72–0.85 | 0.42–0.50 | 0.41–0.49 | 0.40–0.48 |
| text on diff.added@26 / diff.deleted@26 | 5.4 / 6.2 | 7.4 / 8.4 | 5.5 / 6.1 | 5.7 / 6.2 | 5.6 / 6.2 | 7.3 / 6.9 | 7.3 / 7.0 | 7.1 / 6.8 |
| text on status.warning@66 (find match) | 1.79 | 2.14 | 1.62 | 1.91 | 1.84 | 3.63 | 3.65 | 3.46 |

The highlight rows are for information. Selection stays at 1.45–1.75 and line highlight at
1.09–1.12 against the background in every variant, close to Penumbra's 1.53 and 1.10: visible, not
loud.

## Variants

### Penumbra Midnight (dark)

Near-black OLED background `#0D0D12` with an even darker panel `#050409`, so the editor reads as a
slightly lifted page on a black frame. Text 13:1, accents 7.8–13:1 (Penumbra 6.1–10.6), each accent
the same hue as Penumbra's, a little lighter.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#050409` | 1.05 | ui.panel |
| penumbra | `#0D0D12` | 1.00 | ui.background |
| twilight | `#1A1A21` | 1.12 | ui.line_highlight |
| shadowband | `#2C2C35` | 1.40 | ANSI 0 |
| limb | `#30313B` | 1.50 | ui.border |
| antumbra | `#3A3B48` | 1.75 | ui.selection |
| dust | `#5D5E67` | 3.01 | ui.invisible |
| haze | `#898994` | 5.60 | ui.text_muted; ANSI 8 |
| earthshine | `#9792C1` | 6.64 | syntax.comment |
| corona | `#D3D3DB` | 13.02 | ui.text; ANSI 7 |
| photosphere | `#ECEDF2` | 16.58 | ui.text_bright; ANSI 15 |
| chromosphere | `#FF7C7F` | 7.79 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#F0A04F` | 9.09 | syntax.constant, diff.conflict |
| gold | `#EFD272` | 13.04 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#91D570` | 11.04 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#6BD8DC` | 11.52 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#90B8FF` | 9.68 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#ED91E3` | 9.01 | syntax.keyword; ANSI 5, 13 |

Trade-offs: the background is not pure black, because `#000000` with bright text smears on many OLED
panels when scrolling and leaves no darker step for the panel; `#0D0D12` keeps the near-black look.
Selection goes up to 1.75 so it stays visible on the darker ground.

### Penumbra Clear (dark)

Penumbra's neutrals unchanged (same background, panel, text, selection) and the accents retuned so
they stay apart under colour-vision deficiency.

- **Remapped:** `diff.added` → sky (blue) instead of aurora (green). Why: red against green is the
  pair protanopes and deuteranopes lose; blue against red differs along the blue–yellow axis, which
  both keep, and tritanopes keep the red–green axis, so blue/red survives all three. GitHub's
  protanopia/deuteranopia themes also show additions in blue. Everything else keeps its hue:
  deleted and error stay coral-red, modified and warning gold, conflict orange; they are separated
  by lightness (gold L 0.89, orange 0.79, red 0.72), which every simulation preserves.
- **Retuned:** every accent moved by ΔE ≤ 5.6 from Penumbra's; the biggest moves are diamond (lighter),
  gold (lighter, more chroma), horizon (more yellow and saturated), aurora and prominence (less
  chroma). Comment loses some chroma (0.065 → 0.049).

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#15151E` | 1.08 | ui.panel |
| penumbra | `#1D1D26` | 1.00 | ui.background |
| twilight | `#252530` | 1.10 | ui.line_highlight |
| shadowband | `#31313F` | 1.31 | ANSI 0 |
| limb | `#363645` | 1.41 | ui.border |
| antumbra | `#3B3B4F` | 1.53 | ui.selection |
| dust | `#616270` | 2.78 | ui.invisible |
| haze | `#838595` | 4.58 | ui.text_muted; ANSI 8 |
| earthshine | `#918EAF` | 5.33 | syntax.comment |
| corona | `#C1C3D0` | 9.54 | ui.text; ANSI 7 |
| photosphere | `#E3E4EC` | 13.20 | ui.text_bright; ANSI 15 |
| chromosphere | `#F47978` | 6.25 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#FFA237` | 8.34 | syntax.constant, diff.conflict |
| gold | `#FDD65E` | 11.91 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#9DCE86` | 9.24 | syntax.string; ANSI 2, 10 |
| diamond | `#71DEE2` | 10.55 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#7EB5FF` | 7.91 | ui.focus, syntax.function, diff.added; ANSI 4, 12 |
| prominence | `#D696D3` | 7.30 | syntax.keyword; ANSI 5, 13 |

Trade-offs: horizon `#FFA237` and gold `#FDD65E` are more saturated than Penumbra's; both stay
below neon (chroma 0.16 and 0.14 in OKLCH), but Clear looks a touch brighter overall. ANSI red and
green (slots 1/2) are still close for deuteranopes (ΔE 7.3; Penumbra 6.1), because ANSI green must
stay green; terminal diffs should use the `diff.*` roles where a port allows (delta, lazygit,
git config), not ANSI green.

### Penumbra Dusk (dark)

Warm, amber-tinted neutrals (hue 60°) and softer blues for evening work. Text is a warm off-white
`#CFC5BD`; blue and cyan are capped at OKLCH chroma 0.085 and 0.075 (Penumbra 0.121 and 0.097);
comment shifts from violet to a dusty mauve (hue 320°) so it doesn't read cold.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#1C140F` | 1.08 | ui.panel |
| penumbra | `#241C17` | 1.00 | ui.background |
| twilight | `#2D251E` | 1.11 | ui.line_highlight |
| shadowband | `#3C3128` | 1.33 | ANSI 0 |
| limb | `#42362C` | 1.43 | ui.border |
| antumbra | `#4B3B2D` | 1.57 | ui.selection |
| dust | `#6D6258` | 2.82 | ui.invisible |
| haze | `#94877D` | 4.80 | ui.text_muted; ANSI 8 |
| earthshine | `#A18CA6` | 5.44 | syntax.comment |
| corona | `#CFC5BD` | 9.87 | ui.text; ANSI 7 |
| photosphere | `#E8E2DD` | 13.05 | ui.text_bright; ANSI 15 |
| chromosphere | `#F77780` | 6.31 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#D59049` | 6.31 | syntax.constant, diff.conflict |
| gold | `#EDC37D` | 10.13 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#9FBF6C` | 8.09 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#93DBCE` | 10.58 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#8CB6E1` | 7.89 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#F0A5C8` | 8.71 | syntax.keyword; ANSI 5, 13 |

Low blue light, measured as the linear sRGB blue channel: background −56 %, text −19 %, accents
−9 % on average against Penumbra. That is a softer screen, not a blue-light filter: function must
stay blue, so a real reduction belongs to the OS night mode. Trade-off: horizon `#D59049` sits at
6.31:1, the lowest constant of the dark variants; a brighter orange would crowd gold, which is
already warmer here.

### Penumbra Rose (dark)

Deep plum background `#281821` (hue 345°, chroma 0.03), pink-tinted panel, border, selection and
text. Accents are Penumbra's, re-solved against the new background; keyword moves 4° pinker.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#1E1119` | 1.08 | ui.panel |
| penumbra | `#281821` | 1.00 | ui.background |
| twilight | `#312129` | 1.11 | ui.line_highlight |
| shadowband | `#412C38` | 1.32 | ANSI 0 |
| limb | `#47313D` | 1.43 | ui.border |
| antumbra | `#533546` | 1.58 | ui.selection |
| dust | `#725D68` | 2.80 | ui.invisible |
| haze | `#9B828F` | 4.81 | ui.text_muted; ANSI 8 |
| earthshine | `#998BB6` | 5.41 | syntax.comment |
| corona | `#D3C1CA` | 9.86 | ui.text; ANSI 7 |
| photosphere | `#EADFE4` | 13.01 | ui.text_bright; ANSI 15 |
| chromosphere | `#F4787E` | 6.30 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#E79A4B` | 7.34 | syntax.constant, diff.conflict |
| gold | `#E9CB71` | 10.66 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#8CCB72` | 8.77 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#65CBCF` | 8.85 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#88B2FE` | 7.92 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#E787D4` | 7.09 | syntax.keyword; ANSI 5, 13 |

Trade-offs: the tinted background lowers contrast for reds and pinks slightly, so chromosphere sits
at 6.30 and prominence at 7.09. Comment stays violet (300°) rather than pink so that it doesn't merge
with the background tint or with keywords.

### Penumbra Light (light)

Cool, near-white background `#F9FAFD` with a light grey panel and a blue-grey selection `#C9D1EA`.
Text `#363943` at 11:1. Accents are deep versions of Penumbra's hues at 6.3–8.5:1.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#F2F4FA` | 1.05 | ui.panel |
| penumbra | `#F9FAFD` | 1.00 | ui.background |
| twilight | `#EEF0F7` | 1.09 | ui.line_highlight |
| shadowband | `#DEE1EA` | 1.25 | ANSI 15 |
| limb | `#D6D9E2` | 1.35 | ui.border |
| antumbra | `#C9D1EA` | 1.46 | ui.selection |
| dust | `#9A9DA4` | 2.60 | ui.invisible; ANSI 7 |
| haze | `#6A6D77` | 4.95 | ui.text_muted; ANSI 8 |
| earthshine | `#665E92` | 5.62 | syntax.comment |
| corona | `#363943` | 11.04 | ui.text; ANSI 0 |
| photosphere | `#23262C` | 14.53 | ui.text_bright |
| chromosphere | `#B8112A` | 6.38 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#862B00` | 8.53 | syntax.constant, diff.conflict |
| gold | `#775800` | 6.33 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#086B00` | 6.46 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#00666F` | 6.43 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#1C53C0` | 6.60 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#922F89` | 6.73 | syntax.keyword; ANSI 5, 13 |

Trade-offs, shared by all light variants:
- **Gold cannot be yellow.** At ≥ 6:1 on white the lightest possible yellow is a dark ochre;
  `#775800` (hue 85°) is the least olive option. Pushing the hue toward 90°+ goes olive and muddy.
- **Orange becomes rust.** With red, orange and gold all near L 0.45–0.50, the sRGB gamut leaves
  too little chroma to separate them by hue alone, so horizon is darker (8.5:1, `#862B00`) and
  separates by lightness (ΔE 11.0 to both gold and red).
- Syntax contrast margins are small (6.3–6.4 for the lighter accents) because a darker accent on
  white quickly loses its hue; I kept them as light as the rule allows.

### Penumbra Blush (light)

Penumbra Light on a soft pink-white page `#FEF4F7`: pink-tinted panel, border and selection
(`#E7C6D2`), warm plum-grey text `#433339`, comment a little pinker (hue 304°). The accents are
Light's, re-solved against the pink background.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#F7EEF1` | 1.06 | ui.panel |
| penumbra | `#FEF4F7` | 1.00 | ui.background |
| twilight | `#F5EAEE` | 1.09 | ui.line_highlight |
| shadowband | `#E8DADF` | 1.26 | ANSI 15 |
| limb | `#E0D2D7` | 1.36 | ui.border |
| antumbra | `#E7C6D2` | 1.45 | ui.selection |
| dust | `#A4979C` | 2.60 | ui.invisible; ANSI 7 |
| haze | `#76686D` | 4.91 | ui.text_muted; ANSI 8 |
| earthshine | `#6F598A` | 5.62 | syntax.comment |
| corona | `#433339` | 11.01 | ui.text; ANSI 0 |
| photosphere | `#2A2124` | 14.53 | ui.text_bright |
| chromosphere | `#B51422` | 6.31 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#822A00` | 8.55 | syntax.constant, diff.conflict |
| gold | `#755600` | 6.31 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#076900` | 6.44 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#00646D` | 6.41 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#1A50BD` | 6.66 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#902D87` | 6.70 | syntax.keyword; ANSI 5, 13 |

Trade-off: the accents are within ΔE 1 of Light's (comment 2.1), so the two themes differ only in the page and
greys (see recommendation 3).

### Penumbra Paper (light)

Warm sepia page `#F7EFE0` (hue 85°, chroma 0.022), brown-black text `#43341B`, a tan selection
`#D7C7AD`; accents with 5–22 % less chroma than Light's, like printed ink.

| Name | Hex | Contrast | Role(s) |
|---|---|---|---|
| umbra | `#F2E9DC` | 1.05 | ui.panel |
| penumbra | `#F7EFE0` | 1.00 | ui.background |
| twilight | `#EFE5D6` | 1.09 | ui.line_highlight |
| shadowband | `#E3D6C3` | 1.25 | ANSI 15 |
| limb | `#DBCEBB` | 1.36 | ui.border |
| antumbra | `#D7C7AD` | 1.45 | ui.selection |
| dust | `#A09482` | 2.61 | ui.invisible; ANSI 7 |
| haze | `#736650` | 4.91 | ui.text_muted; ANSI 8 |
| earthshine | `#65597D` | 5.61 | syntax.comment |
| corona | `#43341B` | 10.53 | ui.text; ANSI 0 |
| photosphere | `#2C2314` | 13.54 | ui.text_bright |
| chromosphere | `#A6223A` | 6.31 | syntax.variable, diff.deleted, status.error; ANSI 1, 9 |
| horizon | `#7C2700` | 8.56 | syntax.constant, diff.conflict |
| gold | `#715200` | 6.32 | syntax.type, diff.modified, status.warning; ANSI 3, 11 |
| aurora | `#2B6211` | 6.43 | syntax.string, diff.added; ANSI 2, 10 |
| diamond | `#005F68` | 6.48 | ui.link, syntax.operator; ANSI 6, 14 |
| sky | `#1A52A1` | 6.65 | ui.focus, syntax.function; ANSI 4, 12 |
| prominence | `#843072` | 6.94 | syntax.keyword; ANSI 5, 13 |

Trade-offs: the cream background eats into red and gold contrast, so error and warning end closest
of all variants (ΔE 15.63). Raising it means a darker gold (brown) or a pinker red (closer to
keyword); I left it at the rule with a small margin.

## Light-variant ANSI convention

ANSI names are literal on light backgrounds (as Solarized Light, One Light and Catppuccin Latte do):

| Slot | Light, Blush, Paper | Why |
|---|---|---|
| 0 black | corona (text) | programs print "black" expecting it readable |
| 7 white | dust (invisible, ≈2.6:1) | stays faintly visible instead of vanishing |
| 8 bright black | haze (muted, ≥4.9:1) | used for dim text: autosuggestions, fzf, git hints |
| 15 bright white | shadowband (≈1.25:1) | light chip colour, lighter than 7 as the name implies |
| 1–6, 9–14 | the same accents as the syntax roles | same as Penumbra: bright keeps the hue |

The alternative, swapping black and white (Tokyo Night Day style), makes "white" text readable but
"black" text invisible, and black is the more common foreground in CLI tools. Programs that print
plain white text on the assumption of a dark terminal will be hard to read on any light theme.

## Colour-vision simulation (Clear)

Method: each hex is linearised (sRGB transfer function, as in `colour.py`), multiplied by the
severity-1.0 matrix, re-encoded to sRGB (clipped to 0–1), and the simulated colours are compared
with `delta_e`. Matrices from Machado, Oliveira & Fernandes, "A Physiologically-based Model for
Simulation of Color Vision Deficiency", IEEE TVCG 15(6), 2009, Table 1, severity 1.0, verified
against the authors' page
(https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html). The page labels
them protanomaly/deuteranomaly/tritanomaly at severity 1.0, which it states is dichromacy. The page
does not say whether they apply to linear or gamma-encoded RGB; I applied them in linear RGB, as the
task asked. I checked the matrices against the authors' page, not the paper PDF.

```
protanopia                       deuteranopia                     tritanopia
 0.152286  1.052583 -0.204868     0.367322  0.860646 -0.227968     1.255528 -0.076749 -0.178779
 0.114503  0.786281  0.099216     0.280085  0.672501  0.047413    -0.078411  0.930809  0.147602
-0.003882 -0.048116  1.051998    -0.011820  0.042940  0.968881     0.004733  0.691367  0.303900
```

| Simulated ΔE | Rule | Penumbra P / D / T | Clear P / D / T |
|---|---|---|---|
| diff.added / diff.deleted | ≥ 15 | 18.1 / 6.1 / 26.3 | 19.9 / 19.3 / 30.2 |
| status.error / status.warning | ≥ 15 | 21.1 / 14.1 / 19.4 | 24.6 / 18.3 / 20.5 |
| closest syntax pair | ≥ 6 | 3.3 / 2.1 / 4.8 | 7.0 / 7.1 / 7.1 |
| diff.conflict / diff.deleted | info | 10.4 / 6.8 / 8.0 | 14.1 / 10.9 / 7.3 |
| diff.added / diff.modified | info | 3.3 / 8.0 / 15.0 | 26.4 / 30.1 / 21.5 |
| ANSI red / green (slots 1, 2) | info | 18.1 / 6.1 / 26.3 | 17.7 / 7.3 / 25.0 |

Clear meets 6 for every syntax pair with a margin of 1.0 under all three simulations, so 6 is the
threshold I recommend (8 would need larger hue shifts away from Penumbra). The closest pairs are
function against keyword under protanopia and deuteranopia (blue and pink both turn blue) and keyword
against constant under tritanopia. Conflict against deleted (not a rule) is the weakest diff pair
under tritanopia, 7.3; conflict also shows a different gutter icon in most tools, so I didn't trade
anything for it.

## Rules I'd change

- None of B1–B6 needs changing; adopt as written.
- Add, as a port check rather than a palette rule, text on the find-match highlight (see
  recommendation 1).
- Keep the syntax ΔE rule at 10. Light variants reach 10.5–11.0 and Paper's tightest pair is 10.52
  (type against constant); 12 would force gold toward brown on every light variant.

## Open questions

1. Same names in every file (my recommendation), or per-variant names? If same, `docs/palette.md`'s
   "umbra (darkest) to photosphere (brightest)" needs rewording for light variants.
2. Clear's added blue: reuse sky (function, focus) as now, or add a 19th colour just for additions?
   Reusing keeps the palette small; a separate colour would keep "sky means function" true in Clear.
3. Keep Blush and Rose, or ship five variants?
4. Adding palettes is not enough to ship them: `vscode/package.json` lists themes by hand and
   `tests/test_generate.py::test_extension_lists_one_theme_per_palette_file` fails until it lists
   every palette. In a scratch copy of the repo at commit `acf72af` with the seven files added, `python -m
   penumbra.generate` wrote all eight VS Code themes and the rest of the suite passed (57 passed,
   1 failed: that test).
5. Should Dusk go further on blue light (blue at chroma ~0.06, nearer grey-blue) at the cost of
   function looking less blue?
