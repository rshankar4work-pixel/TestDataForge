# Contributing

Thanks for considering a contribution.

## Before opening a pull request

1. Open an issue for substantial changes so the approach can be discussed.
2. Keep pull requests focused and include tests for behavior changes.
3. Update documentation and examples when changing the public interface.
4. Do not include real personal data, secrets, credentials, or production exports.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Pull request checklist

- [ ] Tests pass locally.
- [ ] New behavior has tests.
- [ ] Documentation is updated.
- [ ] No real personal data or secrets are included.
