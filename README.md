# mypackage

![CI](https://github.com/blekthsety52-dev/mypackage/actions/workflows/ci.yml/badge.svg)
![Release](https://github.com/blekthsety52-dev/mypackage/actions/workflows/release.yml/badge.svg)
[![PyPI version](https://badge.fury.io/py/mypackage.svg)](https://badge.fury.io/py/mypackage)
[![codecov](https://codecov.io/gh/blekthsety52-dev/mypackage/branch/main/graph/badge.svg?token=c0a8499d-7815-4943-80d2-466dd8e01991)](https://codecov.io/gh/blekthsety52-dev/mypackage)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A sample Python package initialized with modern tooling.

## Features

- Modern `pyproject.toml` packaging (setuptools + setuptools-scm)
- `src` layout
- `pytest` test suite with coverage
- `ruff` linting and formatting
- `mypy` static type checking
- `bandit` + `safety` security scanning
- GitHub Actions CI on Python 3.9–3.12 (Linux, macOS, Windows)
- Automated PyPI publishing via Trusted Publishing
- Automated GitHub Releases on tag push
- Dependabot for automatic dependency updates

## Installation

```bash
pip install mypackage
```

## Development

```bash
# Install with dev extras (tests, lint, type, security)
pip install -e ".[dev]"

# Run tests
pytest

# Run lint
ruff check src tests
ruff format --check src tests

# Type check
mypy src/mypackage

# Security scan
bandit -r src/mypackage
safety check
```

## License

MIT