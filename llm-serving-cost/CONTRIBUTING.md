# Contributing

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## Development workflow

1. Create a branch from `main`.
2. Run `make format`, `make lint`, `make test`.
3. Submit a pull request with a clear description and test evidence.

## Standards

- Keep changes small and focused.
- Add tests for behavior changes.
- Do not commit secrets.
