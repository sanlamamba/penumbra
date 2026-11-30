# Adding a port

1. Create `templates/<tool>/` with the theme file as `theme.<ext>.j2` and the install steps as
   `README.md.j2`. The generator renders the theme once per variant (`palettes/variants/<slug>.toml`), as
   `<slug>.<ext>`. Use
   roles (`roles.syntax.keyword`), never colour names or hex values.
   If the format is binary or a plist, write a module in `src/penumbra/formats/` instead.
2. Add the port to `ports.toml` at version 0.1.0 and create `changelogs/<tool>.md`.
3. Add a test in `tests/` that parses the generated file with the tool's own format rules (TOML,
   JSON, plist…) and checks the key colours.
4. `just generate` writes `themes/<tool>/`; `just check` must pass.
5. Add the tool's install steps under "Install" in the main README, take it out of "More tools",
   and add a line under "Unreleased" in its changelog.
6. Screenshot it with the tool itself into `assets/<tool>.png` and link it from the template README.

A config the user also edits for other reasons (lazygit, Powerlevel10k) ships as a snippet to
paste in, not a whole file; say so in its README.
