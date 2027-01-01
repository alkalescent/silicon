"""Tests for the names and paths that scripts/build.sh works out."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build.sh"


pytestmark = pytest.mark.skipif(
    sys.platform == "win32", reason="the fake uv is a shell script"
)


def run_build(folder: Path, project: str, mode: str = "standalone") -> list[list[str]]:
    """Run the script with a fake uv, and return the commands it gives to uv."""
    (folder / "pyproject.toml").write_text(f'[project]\nname = "{project}"\n')
    # Runs the `uv run --locked python -c` that reads the name, and prints the rest
    uv = folder / "uv"
    uv.write_text(
        "#!/bin/bash\nshift 3\n"
        f'if [ "$1" = -c ]; then exec "{sys.executable}" "$@"; else echo "$@"; fi\n'
    )
    uv.chmod(0o755)

    result = subprocess.run(
        ["bash", str(SCRIPT)],
        cwd=folder,
        env={
            **os.environ,
            "PATH": f"{folder}{os.pathsep}{os.environ['PATH']}",
            "MODE": mode,
        },
        capture_output=True,
        text=True,
        check=True,
    )
    return [line.split() for line in result.stdout.splitlines()]


@pytest.mark.parametrize(
    ("project", "source"),
    [("ice", "src/ice/cli.py"), ("dry-ice", "src/dry_ice/cli.py")],
)
def test_names(project: str, source: str, tmp_path: Path) -> None:
    """Test the binary gets the project's name and the source is its package."""
    nuitka, _ = run_build(tmp_path, project)

    assert f"--output-filename={project}" in nuitka
    assert nuitka[-1] == source


@pytest.mark.parametrize(
    ("mode", "path"),
    [
        ("standalone", "cli.dist/THIRD_PARTY_NOTICES.txt"),
        ("onefile", "THIRD_PARTY_NOTICES.txt"),
    ],
)
def test_licenses(mode: str, path: str, tmp_path: Path) -> None:
    """Test the licenses go into the folder, or beside a portable file."""
    _, notices = run_build(tmp_path, "ice", mode)

    assert notices[-1] == path


def test_downloads(tmp_path: Path) -> None:
    """Test Nuitka is told to do without the programs that it would fetch."""
    nuitka, _ = run_build(tmp_path, "ice")

    assert "--disable-cache=ccache" in nuitka
    assert "--experimental=force-dependencies-pefile" in nuitka
    assert "--assume-yes-for-downloads" not in nuitka
