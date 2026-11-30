vsce := "@vscode/vsce@4.1.1"
ovsx := "ovsx@1.4.0"

default: check

# Format and apply safe lint fixes.
fix:
    uv run ruff format
    uv run ruff check --fix

# Everything CI runs: format check, lint, types, then tests.
check: && test
    uv run ruff format --check
    uv run ruff check
    uv run mypy -n auto src tests
    uv run basedpyright src tests

# Run the tests with coverage; extra arguments go to pytest.
test *args:
    uv run pytest --cov {{ args }}

# Rewrite every generated file from palettes/.
generate:
    uv run python -m penumbra.generate

# Render the screenshots and variant cards from palettes/ (needs Chromium: extras/assets/README.md).
assets *args:
    uv run --project extras/assets python extras/assets/main.py {{ args }}

# Package the VS Code extension into dist/ (needs Node).
package:
    mkdir -p dist
    cd vscode && npx --yes {{ vsce }} package --out ../dist/

# --skip-duplicate lets a rerun finish a release that one store already took.
# Publish a packaged extension to both stores (release workflow: GitHub OIDC and OVSX_PAT).
publish vsix:
    npx --yes {{ vsce }} publish --oidc --skip-duplicate --packagePath {{ vsix }}
    npx --yes {{ ovsx }} publish --skip-duplicate --packagePath {{ vsix }} --pat "$OVSX_PAT"

# Mutation testing, on demand: a surviving mutant is a change no test notices.
# Narrow it to what changed: just mutate "penumbra.module*"
mutate *pattern:
    uv run mutmut run {{ pattern }}
    uv run mutmut results

# Upgrade the lockfile and hook revisions, then re-run every check.
upgrade: && check
    uv lock --upgrade
    prek autoupdate
