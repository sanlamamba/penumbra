# Releasing

## Versions

Every port has its own semantic version in `ports.toml` (and `vscode/package.json` for VS Code,
which must match), its own `changelogs/<port>.md`, and its own tag: `<port>-vX.Y.Z`, such as
`bat-v0.2.0`. The palette is not versioned; a palette change shows up as a release of each port
whose output it changed.

- **Major**: a role or file name changes, so users must edit their config.
- **Minor**: visible colour changes, or new parts of the tool themed.
- **Patch**: fixes that keep the intended colours (a missed scope, a wrong key).

## Steps

1. Move the port's "Unreleased" changelog entries under the new version and date.
2. Bump its version in `ports.toml` (and `vscode/package.json`).
3. `just check`, commit, then tag: `git tag bat-v0.2.0 && git push --tags`.

The release workflow then:

1. runs `just check`;
2. zips `themes/<port>/` into `penumbra-eclipse-<port>-<version>.zip` and writes its `.sha256`;
3. creates the GitHub release with the changelog section and both files;
4. for `vscode`: packages the `.vsix`, attaches it, and publishes it with `vsce` (Marketplace)
   and `ovsx` (Open VSX).

## Secrets

- `VSCE_PAT`: Azure DevOps token for the Marketplace publisher.
- `OVSX_PAT`: Open VSX access token.

## Consumers

The author's dotfiles pin each port's zip by version and sha256, like their other downloads. A
new release reaches them only when that pin is bumped.
