# silicon

[![CI](https://github.com/alkalescent/silicon/actions/workflows/release.yml/badge.svg)](https://github.com/alkalescent/silicon/actions/workflows/release.yml)
[![PyPI version](https://badge.fury.io/py/silicon.svg)](https://pypi.org/project/silicon/)
[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A Python CLI hello world template with best practices for packaging, testing, and CI/CD.

## ✨ Features

- **Modern CLI**: Built with [Typer](https://typer.tiangolo.com/) for a clean command-line interface
- **Well-Structured**: Source layout with `src/` directory and proper packaging
- **Comprehensive Testing**: pytest with coverage requirements and parallel execution
- **CI/CD Ready**: GitHub Actions workflows for testing, versioning, and releases
- **Multi-Platform**: PyPI, Homebrew, and pre-built binary distribution

## 💖 Support

Love this tool? Your support means the world! ❤️

<table align="center">
  <tr>
    <th>Currency</th>
    <th>Address</th>
    <th>QR</th>
  </tr>
  <tr>
    <td><strong>₿ BTC</strong></td>
    <td><code>bc1qwn7ea6s8wqx66hl5rr2supk4kv7qtcxnlqcqfk</code></td>
    <td><img src="assets/qr_btc.png" width="80" /></td>
  </tr>
  <tr>
    <td><strong>Ξ ETH</strong></td>
    <td><code>0x7cdB1861AC1B4385521a6e16dF198e7bc43fDE5f</code></td>
    <td><img src="assets/qr_eth.png" width="80" /></td>
  </tr>
  <tr>
    <td><strong>ɱ XMR</strong></td>
    <td><code>463fMSWyDrk9DVQ8QCiAir8TQd4h3aRAiDGA8CKKjknGaip7cnHGmS7bQmxSiS2aYtE9tT31Zf7dSbK1wyVARNgA9pkzVxX</code></td>
    <td><img src="assets/qr_xmr.png" width="80" /></td>
  </tr>
  <tr>
    <td><strong>◈ BNB</strong></td>
    <td><code>0x7cdB1861AC1B4385521a6e16dF198e7bc43fDE5f</code></td>
    <td><img src="assets/qr_bnb.png" width="80" /></td>
  </tr>
</table>

## 📦 Installation

### Homebrew (macOS/Linux)

```bash
brew install alkalescent/tap/silicon
```

Use the full name: `silicon` alone is a different program in Homebrew's own catalog.

### PyPI (Recommended)

```bash
uv tool install silicon
```

Then check the command. If your shell does not find it, run `uv tool update-shell` and open a new terminal.

```bash
silicon version
silicon --help
```

### From Source

Clone the repository and install in development mode:

```bash
git clone https://github.com/alkalescent/silicon.git
cd silicon
make install DEV=1  # Install with dev dependencies
uv run silicon --help
```

### Pre-built Binaries

Download from [GitHub Releases](https://github.com/alkalescent/silicon/releases):

| Variant | Description | Format |
|---------|-------------|--------|
| **Portable** | Single file that unpacks itself to a temporary folder at each start | `silicon-{os}-portable` (`.exe` on Windows) |
| **Fast** | Folder that starts without unpacking | `silicon-{os}-fast.tar.gz` |

> **Note**: In the filenames and commands, replace `{os}` with your operating system (e.g., `linux`, `macos`). The examples below use `linux`. For Windows, you may need to use a tool like 7-Zip to extract `.tar.gz` archives.

For **Portable**, download and run directly:
```bash
chmod +x silicon-linux-portable
./silicon-linux-portable --help
```

For **Fast**, extract the archive and run from within:
```bash
tar -xzf silicon-linux-fast.tar.gz
./cli.dist/silicon --help
```

### Build from Source

Build your own binaries using [Nuitka](https://nuitka.net/), which needs a C compiler:

```bash
git clone https://github.com/alkalescent/silicon.git
cd silicon
make install DEV=1  # Install with dev dependencies, which include Nuitka

# Build portable, a single file: ./silicon
MODE=onefile make build

# Build fast, a folder: ./cli.dist/silicon
MODE=standalone make build
```

## 🚀 Usage

The CLI provides simple `hello` and `goodbye` commands.

### Hello Command

Say hello to someone:

```bash
silicon hello                    # Hello, World!
silicon hello --name Developer   # Hello, Developer!
silicon hello -n "Your Name"     # Hello, Your Name!
```

### Goodbye Command

Say goodbye to someone:

```bash
silicon goodbye                  # Goodbye, World!
silicon goodbye --name Developer # Goodbye, Developer!
silicon goodbye -n "Your Name"   # Goodbye, Your Name!
```

### Version

Check the installed version:

```bash
silicon version    # v1.0.0
silicon --version  # v1.0.0
silicon -v         # v1.0.0
```

## 🧪 Testing

Run the test suite:
```bash
make test
```

Run with coverage reporting (requires 90% coverage):
```bash
make cov
```

Run smoke tests:
```bash
make smoke
```

## 🏗️ Architecture

The CLI consists of the following modules:

- **`tools.py`**: Core utility classes
  - `Greeter` class: Simple greeting functionality
  
- **`cli.py`**: Command-line interface using Typer
  - `hello`: Say hello to someone
  - `goodbye`: Say goodbye to someone
  - `version`: Display version

- **`test_tools.py`** / **`test_cli.py`**: Comprehensive test suites

## 📖 Using as a Template

1. Fork or clone this repository, and give your copy your project's name: the workflows use the repository's name for the package, the binaries, and the formula
2. Replace `silicon` with your project name, and `alkalescent` with your GitHub account, in:
   - `pyproject.toml` (name, scripts, URLs, `version-file`, and the wheel's `packages`), where `authors` needs your name too
   - `src/silicon/` directory name
   - Imports in source files and tests
   - `.gitignore` (the generated `_version.py`)
   - README.md and AGENTS.md

   A directory or an import cannot have a hyphen, so the code of `my-tool` goes in `src/my_tool/`. `git grep -nE 'silicon|alkalescent' -- ':!uv.lock'` lists what is left.
3. Run `make install DEV=1`, which also updates `uv.lock`. The checks stop with an error until that file has your project's name
4. Replace the addresses in the Support table with your own, or delete the table and `assets/qr_*.png` (the QR Codes job regenerates the images from the table on every pull request)
5. Add your own functionality in `tools.py` and `cli.py`
6. Update the tests to match, including `tests/smoke.py` and the `test do` block of `.github/templates/formula.rb.template`, which run or look for `hello` and `goodbye`
7. To publish releases, set up:
   - A trusted publisher on PyPI for `release.yml` with the `pypi` environment, and one on TestPyPI for `pr.yml` with the `testpypi` environment
   - A `homebrew-tap` repository under the same owner
   - A `HOMEBREW_TAP_TOKEN` secret holding a token that can push to that repository
8. To have Renovate update the dependencies, add the ID and the private key of a GitHub App that is installed on the repository as the secrets `RENOVATE_APP_ID` and `RENOVATE_APP_PRIVATE_KEY`. The App needs [these permissions](https://docs.renovatebot.com/modules/platform/github/#running-as-a-github-app)

## 📚 Dependencies

- `typer`: Modern CLI framework

[Renovate](https://docs.renovatebot.com/) keeps the packages and the GitHub Actions current. `.github/workflows/renovate.yml` runs it daily, after each run that passes on one of its branches, and on dispatch. It uses a GitHub App's token (the secrets `RENOVATE_APP_ID` and `RENOVATE_APP_PRIVATE_KEY`), and ends with a notice until both exist. `renovate.json` holds the rules:

- **Schedule**: pull requests open on the 1st of the month (UTC), and rebase and merge on any day
- **Release Age**: a release waits 7 days, also in a lock refresh (`exclude-newer` in `pyproject.toml`)
- **Renovate Merges**: minor, patch, and digest updates of the Actions and nuitka in one pull request, ruff and ty in another, and the monthly `uv.lock` refresh, each once every check passes
- **A Person Merges**: majors, and Python's next minor, whose pull request names the places Renovate does not change
- **Lock Refresh**: the packages `pyproject.toml` names without an exact version (typer among them) get no routine pull request of their own, and move here with everything they bring in
- **Checks**: Test, Smoke Binary, and Smoke Homebrew. The jobs that hold a write token or TestPyPI access skip Renovate's branches
- **Releases**: an update's commit ends with `[skip release]`, so merging it publishes no version, and the next release carries it. A security update releases a patch version, and needs the repository's Dependabot alerts on

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.

The pre-built binaries also hold software from other projects. Its licenses are in `cli.dist/THIRD_PARTY_NOTICES.txt` for the fast variant, and in the `.licenses.txt` file next to each portable file on the releases page.
