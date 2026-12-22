> **About this repository.** This is a sandbox copy of python-poetry/tomlkit at commit `cb9cb4c4a434463891592479e1c01cabe5d68e06`, MIT licence (see `LICENSE`; the copyright notices are unchanged). Barg Labs uses it for a method demonstration: coding agents are given tasks in it, with Darz and Dunstan checking every pull request. It is not a fork for development and not a release of tomlkit; please send changes to the upstream project (https://github.com/python-poetry/tomlkit). Upstream CI, release and documentation-hosting files were left out, and `AGENTS.md` is this sandbox's. The toml-test suite (BurntSushi/toml-test at `08ed8697864548b3cdb4b8decbf496bef47e1c82`, MIT licence, its `LICENSE` in `tests/toml-test/`) is included as files, not as a git submodule; only its `tests/` directory.

[github_release]: https://img.shields.io/github/release/sdispater/tomlkit.svg?logo=github&logoColor=white
[pypi_version]: https://img.shields.io/pypi/v/tomlkit.svg?logo=python&logoColor=white
[python_versions]: https://img.shields.io/pypi/pyversions/tomlkit.svg?logo=python&logoColor=white
[github_license]: https://img.shields.io/github/license/sdispater/tomlkit.svg?logo=github&logoColor=white
[github_action]: https://github.com/sdispater/tomlkit/actions/workflows/tests.yml/badge.svg

[![GitHub Release][github_release]](https://github.com/sdispater/tomlkit/releases/)
[![PyPI Version][pypi_version]](https://pypi.org/project/tomlkit/)
[![Python Versions][python_versions]](https://pypi.org/project/tomlkit/)
[![License][github_license]](https://github.com/sdispater/tomlkit/blob/master/LICENSE)
<br>
[![Tests][github_action]](https://github.com/sdispater/tomlkit/actions/workflows/tests.yml)

# TOML Kit - Style-preserving TOML library for Python

TOML Kit is a **1.1.0-compliant** [TOML](https://toml.io/) library.

It includes a parser that preserves all comments, indentations, whitespace and internal element ordering,
and makes them accessible and editable via an intuitive API.

You can also create new TOML documents from scratch using the provided helpers.

Part of the implementation has been adapted, improved and fixed from [Molten](https://github.com/LeopoldArkham/Molten).

## Usage

See the [documentation](https://tomlkit.readthedocs.io/) for more information.

## Limitations

`tomlkit` preserves the original layout of a document, with one exception: a
sub-table that extends an array of tables out of order — for example a
`[fruit.apple.texture]` header that appears after `[[fruit]]` with an unrelated
table in between — is normalized into the array's last element when the document
is re-serialized, rather than kept at its original position. The data is
preserved; only the physical placement of that sub-table changes.

## Installation

If you are using [uv](https://docs.astral.sh/uv), you can
add `tomlkit` to your `pyproject.toml` file by using:

```bash
uv add tomlkit
```

Or just:

```bash
uv pip install tomlkit
```

If not, you can use `pip`:

```bash
pip install tomlkit
```

## Running tests

Please clone the repo with submodules with the following command:
```bash
git clone --recurse-submodules https://github.com/python-poetry/tomlkit.git
```
The `toml-test` submodule is required for running the tests.

You can then run the tests with
```bash
poetry run pytest -q tests
```
