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
    uv run python -m penumbra_eclipse.generate

# Package the VS Code extension into dist/ (needs Node).
package:
    mkdir -p dist
    cd vscode && npx --yes {{ vsce }} package --out ../dist/

# --skip-duplicate lets a rerun finish a release that one store already took.
# Publish a packaged extension to both stores; only the release workflow can (GitHub OIDC).
publish vsix:
    npx --yes {{ vsce }} publish --oidc --skip-duplicate --packagePath {{ vsix }}
    npx --yes {{ ovsx }} publish --trusted-publishing --skip-duplicate --packagePath {{ vsix }}

# Mutation testing, on demand: a surviving mutant is a change no test notices.
# Narrow it to what changed: just mutate "penumbra_eclipse.module*"
mutate *pattern:
    uv run mutmut run {{ pattern }}
    uv run mutmut results

# Upgrade the lockfile and hook revisions, then re-run every check.
upgrade: && check
    uv lock --upgrade
    prek autoupdate
