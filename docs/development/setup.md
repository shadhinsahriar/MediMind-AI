# Local development

1. Install Python 3.12 or newer.
2. Create and activate a virtual environment.
3. Install `requirements-dev.txt`.
4. Copy `.env.example` to `.env`.
5. Run `uvicorn app.main:app --reload`.
6. Run tests with `pytest`.
7. Run lint checks with `ruff check .`.

Do not put secrets in Git. Do not use real patient data in local development
unless the required security, consent, and privacy controls are implemented.
