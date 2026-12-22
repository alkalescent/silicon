"""Tests for the names scripts/build.sh hands to Nuitka."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build.sh"


@pytest.mark.skipif(sys.platform == "win32", reason="the fake uv is a shell script")
@pytest.mark.parametrize(
    ("project", "source"),
    [("ice", "src/ice/cli.py"), ("dry-ice", "src/dry_ice/cli.py")],
)
def test_names(project: str, source: str, tmp_path: Path) -> None:
    """Test the binary gets the project's name and the source is its package."""
    (tmp_path / "pyproject.toml").write_text(f'[project]\nname = "{project}"\n')
    # Runs `uv run --locked python ...`, except for Nuitka, which it only prints
    uv = tmp_path / "uv"
    uv.write_text(
        "#!/bin/bash\nshift 3\n"
        f'if [ "$2" = nuitka ]; then echo "$@"; else exec "{sys.executable}" "$@"; fi\n'
    )
    uv.chmod(0o755)

    result = subprocess.run(
        ["bash", str(SCRIPT)],
        cwd=tmp_path,
        env={**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"},
        capture_output=True,
        text=True,
        check=True,
    )

    command = result.stdout.split()
    assert f"--output-filename={project}" in command
    assert command[-1] == source
