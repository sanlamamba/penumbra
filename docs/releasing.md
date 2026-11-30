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
3. If a palette or the screenshots' scenes changed, `just assets` to render the screenshots and
   variant cards again.
4. `just check`, commit and push to `main`.
5. On GitHub, run the port's release workflow (Actions → Release VS Code → Run workflow).

The VS Code workflow (`.github/workflows/release-vscode.yml`):

1. fails if the tag `vscode-v<version>` already exists or the changelog has no section for it;
2. runs `just check`, which fails if an image the READMEs show is missing, and the asset tool's
   tests, which fail if a screenshot or variant card is stale (no browser needed: they compare
   each image's page with `assets/rendered.json`);
3. pins the store page's images (`vscode/README.md`, `…/raw/main/…`) to the released commit, so
   later changes on `main` never reach the published page, and packages the `.vsix`;
4. publishes it to the Marketplace (`vsce`, Trusted Publishing) and Open VSX (`ovsx`, the
   `OVSX_PAT` secret);
5. last, creates the tag and the GitHub release with the changelog section and the `.vsix`, so a
   failed publish leaves no tag.

## One-time store setup

The Marketplace trusts the release workflow through GitHub OIDC; Open VSX uses one repository
secret, `OVSX_PAT`.

- **Marketplace**: create the publisher `slamamba` at marketplace.visualstudio.com/manage (its
  ID never changes), then under **Trusted Publishing** add a policy for this repository's owner,
  repository and workflow `release-vscode.yml`.
- **Open VSX**: create an Eclipse account with your GitHub username, sign the Publisher Agreement
  on open-vsx.org, create an access token, store it as the repository secret `OVSX_PAT`
  (`gh secret set OVSX_PAT`), and create the namespace `slamamba`
  (`npx ovsx create-namespace slamamba -p <token>`). Rotate the token by replacing the secret.

## Consumers

The author's dotfiles pin each port's zip by version and sha256, like their other downloads; a
new release reaches them only when that pin is bumped. VS Code installs the extension from the
Marketplace and updates it like any other.
