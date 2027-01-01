# AGENTS.md

## Overview

This repo is a Python CLI hello world template (`silicon/`): a minimal example for building command-line tools with typer, including test setup, CI, and Nuitka binary builds.

## CI Checks

All changes must pass these checks before merging (runs on ubuntu, macOS, and Windows):

```bash
make lint      # ruff check . && ruff format --check .
make type      # ty check src tests
make cov       # pytest with coverage (threshold enforced)
```

The coverage minimum is 90%. Write a test to hold a behavior, never only to raise the number.

Code that a person wrote stays, even when nothing calls it, and so do its tests. Commit `a6c140c4b` is the last one before agents wrote code here, so everything in it is a person's. Once a month, remove code that an agent wrote and nothing uses, together with the tests that only hold it.

## Running Checks Locally

```bash
make ci                # install deps (frozen lockfile, requires uv)
make lint              # lint + format check
make type              # type check (ty)
make test              # unit tests only
make cov               # unit tests with coverage
make smoke             # smoke tests (tests/smoke.py)
make format            # auto-fix lint + format
```

## Project Structure

- `src/silicon/`: core CLI module (Greeter, CLI app)
- `tests/`: pytest unit tests and smoke tests
- `scripts/`: utility scripts (build, QR codes, version)
- `pyproject.toml`: project config, dependencies, and tool settings
- `Makefile`: build/test/lint commands

## Key Conventions

- **Package manager**: `uv` (all commands run via `uv run`)
- **Type checker**: `ty` (astral, not mypy)
- **Linter/Formatter**: `ruff`
- **Test runner**: `pytest` with `pytest-xdist` (`-n auto`) and `pytest-cov`
- **Python version**: 3.13 or later (CI tests 3.13 and 3.15, the release binaries use the one in `.python-version`)
