# Contributing

## Setup

```bash
git clone https://github.com/RaviAdluru/XPlaneControls.git
cd XPlaneControls
python -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
pip install -e .
```

## Workflow

1. Pull the latest `main`: `git pull origin main`
2. Create a branch: `git checkout -b feature/your-feature-name`
3. Implement your changes
4. Write or update tests
5. Run `pytest tests/ -v` — all tests must pass
6. Run `ruff check src/ tests/` — no lint errors
7. Commit with a clear message: `git commit -m "feat: implement PID controller"`
8. Push: `git push origin feature/your-feature-name`
9. Open a Pull Request on GitHub

## Branch Naming

- `feature/` — new functionality (e.g. `feature/circle-trajectory`)
- `fix/` — bug fix (e.g. `fix/heading-wraparound`)
- `docs/` — documentation only
- `refactor/` — code cleanup without behavior change

## Commit Messages

Use conventional format: `type: short description`

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`

## Code Style

- Type hints on all public function signatures
- Docstrings on all public classes and methods
- Run `ruff format src/ tests/` before committing
