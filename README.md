# mypackage

A sample Python package initialized with modern tooling.

## Features

- Modern `pyproject.toml` packaging (hatchling)
- `src` layout
- `pytest` test suite with coverage
- `ruff` linting and formatting
- GitHub Actions CI

## Installation

```bash
pip install -e .
```

## Development

```bash
# Install with dev extras (tests + lint)
pip install -e ".[dev]"

# Run tests
pytest

# Run lint
ruff check src tests
ruff format --check src tests
```

## License

MIT