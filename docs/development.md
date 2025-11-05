# Development Guide

## Tooling

- [uv](https://github.com/astral-sh/uv) manages dependencies and virtual environments.
- [Ruff](https://github.com/astral-sh/ruff) is used for linting and code formatting.
- [pytest](https://pytest.org) powers the test suite.
- [MkDocs](https://www.mkdocs.org/) builds the documentation site.

## Installing Dependencies

```bash
uv sync --group dev --group docs
```

This installs the runtime dependencies plus the default development group defined in `pyproject.toml`.

## Common Tasks

| Command | Description |
| --- | --- |
| `make sync` | Synchronise dependencies (installs base, dev, and docs groups). |
| `make lint` | Run Ruff lint checks. |
| `make format` | Apply Ruff formatting. |
| `make typecheck` | Run mypy against the package. |
| `make test` | Execute the pytest suite. |
| `make check` | Run linting, type checking, and tests sequentially. |
| `make docs` | Build the MkDocs site into `site/`. |
| `make docs-serve` | Serve docs locally with live reload. |
| `make build` | Build source and wheel distributions via `uv build`. |

All `make` targets delegate to `uv run`, so manual activation of `.venv` is optional.

## Running the Examples

Use `uv run` to execute scripts inside the managed environment:

```bash
uv run python examples/recognize_faces_in_pictures.py
```

Ensure the required model files from `face_recognition_models` are available; they are installed automatically when syncing dependencies.

## Documentation Workflow

Documentation lives in `docs/` and is written in Markdown. After making changes:

```bash
make docs
```

or start a live server:

```bash
make docs-serve
```

MkDocs configuration resides in `mkdocs.yml`.
