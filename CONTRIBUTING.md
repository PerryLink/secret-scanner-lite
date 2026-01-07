# Contributing to secret-scanner-lite

Thank you for your interest in contributing.

This project is currently **maintained primarily by a single maintainer**. Community contributions are welcome, but roadmap direction, final review, and release decisions are still personally curated.

## Current Maintenance Status

- Active but individually maintained
- Issues and pull requests are reviewed as time permits
- Small, focused, high-signal contributions are preferred

## How to Report a Bug

Please open an Issue and include:

1. A clear title
2. Your environment
   - Python version
   - OS
   - installation method
3. Steps to reproduce
4. Expected behavior
5. Actual behavior
6. Logs / terminal output / screenshots if available
7. A minimal reproducible example if possible

Good issue reports dramatically increase fix speed.

## Local Development Setup

```bash
git clone https://github.com/PerryLink/secret-scanner-lite.git
cd secret-scanner-lite
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell users can adapt accordingly
pip install -e .[dev]
pytest
```

## Code Style

Please make sure your contribution follows:

- PEP 8
- Ruff lint checks
- mypy type checks
- pytest test coverage for behavior changes

Recommended validation before opening a PR:

```bash
ruff check secret_scanner tests
mypy secret_scanner
pytest
```

## Pull Request Workflow

1. Fork the repository
2. Create a focused feature branch
3. Keep the change set small and reviewable
4. Add or update tests
5. Run lint, type checks, and tests locally
6. Open a Pull Request with:
   - problem statement
   - solution summary
   - testing notes
   - screenshots or terminal examples if relevant

## What Kind of Contributions Are Most Helpful?

- New secret detection rules
- False positive reduction
- Better Git hook UX
- Documentation improvements
- CI/CD hardening
- Cross-platform compatibility fixes

## Communication Notes

Please be respectful, concise, and technical in Issues and PRs. Clear reproduction steps and measurable outcomes are strongly preferred.

## Call to Action

If you find this project helpful, please give it a ⭐️ Star!
