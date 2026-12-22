#!/usr/bin/env python3
"""Smoke tests for verifying installation and CLI functionality.

Prerequisites:
    The package must be installed (e.g., `uv sync` or `pip install -e .`) before
    running these tests, as they verify both package imports and CLI functionality.

Usage:
    # Test installed package CLI
    python tests/smoke.py silicon

    # Test a specific binary
    python tests/smoke.py ./silicon-macos-portable
"""

import importlib
import os
import subprocess
import sys
import tomllib
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    """Run a command and return the completed process. Raises on error."""
    # Using check=True to automatically raise CalledProcessError on non-zero exit codes.
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def get_project_name() -> str:
    """Get the project's name, which is also its command, from pyproject.toml."""
    # Assumes Python 3.11+ for tomllib
    current_path = Path(__file__).resolve().parent
    while current_path != current_path.parent:
        pyproject_path = current_path / "pyproject.toml"
        if pyproject_path.exists():
            with open(pyproject_path, "rb") as f:
                data = tomllib.load(f)
            return data["project"]["name"]
        current_path = current_path.parent
    raise RuntimeError("Could not find pyproject.toml in parent directories.")


def get_package_name() -> str:
    """Get the name to import, which has "_" where the project's name has "-"."""
    return get_project_name().replace("-", "_")


def test_version(cmd: list[str]) -> None:
    """Test version command works."""
    result = run([*cmd, "version"])
    version = result.stdout.strip()
    assert version, "version output empty"
    assert version.startswith("v"), "version should start with 'v'"
    # CI sets EXPECTED_VERSION to the version it built, for example the tag.
    # Under GitHub Actions it must be set, so a job that drops it fails. An
    # empty value means CI lost that version, so the check fails on it too.
    expected = os.environ.get("EXPECTED_VERSION")
    if os.environ.get("GITHUB_ACTIONS") == "true":
        assert expected is not None, "EXPECTED_VERSION is unset under GitHub Actions"
    if expected is not None:
        assert expected, "EXPECTED_VERSION is set but empty"
        assert version == expected, f"version {version} != expected {expected}"
    print(f"[+] version: {version}")


def test_help(cmd: list[str]) -> None:
    """Test help command works."""
    result = run([*cmd, "--help"])
    out = result.stdout
    assert "hello" in out, "missing hello command"
    assert "goodbye" in out, "missing goodbye command"
    print("[+] help")


def test_hello(cmd: list[str]) -> None:
    """Test hello command works."""
    result = run([*cmd, "hello"])
    out = result.stdout.strip()
    assert "Hello, World!" in out, "hello output unexpected"
    print("[+] hello")


def test_goodbye(cmd: list[str]) -> None:
    """Test goodbye command works."""
    result = run([*cmd, "goodbye"])
    out = result.stdout.strip()
    assert "Goodbye, World!" in out, "goodbye output unexpected"
    print("[+] goodbye")


def test_module_invocation() -> None:
    """Test python -m <package> works."""
    package = get_package_name()
    result = run([sys.executable, "-m", package, "version"])
    version = result.stdout.strip()
    assert version, "module version output empty"
    print(f"[+] python -m {package} version: {version}")


def test_imports() -> None:
    """Test package imports work correctly."""
    package = get_package_name()

    # Test main package imports
    pkg = importlib.import_module(package)
    assert hasattr(pkg, "Greeter")
    assert hasattr(pkg, "__version__")
    assert pkg.__version__, "version is empty"

    # Test submodule imports
    tools_module = importlib.import_module(f"{package}.tools")
    assert hasattr(tools_module, "Greeter")

    cli_module = importlib.import_module(f"{package}.cli")
    assert hasattr(cli_module, "app")
    assert hasattr(cli_module, "hello")
    assert hasattr(cli_module, "goodbye")
    assert hasattr(cli_module, "version")

    print(f"[+] imports: Greeter, __version__={pkg.__version__}")


def main() -> None:
    """Run smoke tests."""
    # Command can be passed as args (e.g., "./binary" or "package")
    cmd = sys.argv[1:] or [get_project_name()]

    print(f"Running smoke tests with: {' '.join(cmd)}")
    try:
        # Package-level verification (requires package to be installed)
        test_imports()
        test_module_invocation()

        # CLI tests with provided command
        test_version(cmd)
        test_help(cmd)
        test_hello(cmd)
        test_goodbye(cmd)
        print("All smoke tests passed!")
    except (subprocess.CalledProcessError, AssertionError) as e:
        print("\nSmoke test failed!", file=sys.stderr)
        if isinstance(e, subprocess.CalledProcessError):
            print(
                f"Command '{' '.join(e.cmd)}' failed with exit code {e.returncode}.",
                file=sys.stderr,
            )
            if e.stderr:
                print(f"Stderr:\n{e.stderr.strip()}", file=sys.stderr)
        else:
            print(f"Assertion failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
