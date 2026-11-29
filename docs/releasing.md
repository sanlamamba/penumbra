# Releasing

## Versions

Every port has its own semantic version in `ports.toml` (VS Code: `vscode/package.json`), its own
changelog (VS Code: `vscode/CHANGELOG.md`, others `changelogs/<port>.md`), and its own tag:
`<port>-vX.Y.Z`, such as `vscode-v0.1.0`. The palette is not versioned; a palette change shows up
as a release of each port whose output it changed.

- **Major**: a role or file name changes, so users must edit their config.
- **Minor**: visible colour changes, new parts of the tool themed, or a new theme variant.
- **Patch**: fixes that keep the intended colours (a missed scope, a wrong key).

The Marketplace takes plain `major.minor.patch` only, without pre-release suffixes.

## Steps

Releases are rare, so nothing publishes on push; a release is started by hand.

1. Move the port's "Unreleased" changelog entries under the new version and date.
2. Bump its version (`vscode/package.json` for VS Code).
3. `just check`, commit and push to `main`.
4. On GitHub, run the port's release workflow (Actions → the VS Code release workflow → Run workflow).

The VS Code workflow (`.github/workflows/release-vscode.yml`):

1. fails if the tag `vscode-v<version>` already exists or the changelog has no section for it;
2. runs `just check` and packages the `.vsix`;
3. publishes it to the Marketplace (`vsce`) and Open VSX (`ovsx`) through Trusted Publishing;
4. last, creates the tag and the GitHub release with the changelog section and the `.vsix`, so a
   failed publish leaves no tag.

## One-time store setup

No tokens are stored: both stores trust the release workflow through GitHub OIDC.

- **Marketplace**: create the publisher `sanlamamba` at marketplace.visualstudio.com/manage (its
  ID never changes), then under **Trusted Publishing** add a policy for this repository's owner,
  repository and workflow `release-vscode.yml`.
- **Open VSX**: create an Eclipse account with your GitHub username, sign the Publisher Agreement
  on open-vsx.org, and create the namespace `sanlamamba` (`npx ovsx create-namespace sanlamamba`).
  `ovsx publish --trusted-publishing` exists; how Open VSX links it to this repository is not yet
  verified (Phase 2).

## Consumers

The author's dotfiles pin each port's zip by version and sha256, like their other downloads; a
new release reaches them only when that pin is bumped. VS Code installs the extension from the
Marketplace and updates it like any other.
