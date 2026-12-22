#!/bin/bash

set -eu

# The project's name, which the binary gets. The package's folder under src/
# has "_" where the name has "-".
NAME=$(uv run --locked python -c \
  "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project']['name'])")

MODE="${MODE:-standalone}"

uv run --locked python -m nuitka \
  --mode="${MODE}" \
  --output-filename="${NAME}" \
  --report=nuitka-report.xml \
  --remove-output \
  --assume-yes-for-downloads \
  "src/${NAME//-/_}/cli.py"

# The licenses go into the folder, or beside a portable file
NOTICES=THIRD_PARTY_NOTICES.txt
if [ "${MODE}" = standalone ]; then NOTICES="cli.dist/${NOTICES}"; fi
uv run --locked python scripts/notices.py nuitka-report.xml "${NOTICES}"
