# FastAPI Healthcare AI Backend

A scalable **modular monolith** starter for a personal healthcare AI platform.

## Architecture principles
- One FastAPI application, separated into business modules.
- Each module owns its routes, schemas, services, repositories, and models.
- Shared infrastructure lives in `core/`, `db/`, and `integrations/`.
- AI infrastructure is separated from healthcare business modules.
- Modules should communicate through service interfaces, not by importing another module's database internals.
- Start with one deployable application. Split services only when there is a measurable need.

## Quick start (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/v1/health

## Project structure

```text
app/
  api/                 API versioning and top-level routers
  core/                Settings, logging, security, exceptions
  db/                  SQLAlchemy base, session and database setup
  dependencies/        Shared FastAPI dependencies
  integrations/        External providers and infrastructure adapters
  modules/             Healthcare business modules
  ai/                  LLM, RAG, embeddings, agents and evaluation
  workers/             Background jobs and scheduled tasks
  main.py              FastAPI application factory / entry point
tests/
  unit/
  integration/
  api/
alembic/               Database migrations
docs/                  Architecture and module documentation
scripts/               Local maintenance scripts
```

## Business modules
- `user_profile`
- `medical_documents`
- `health_assistant`
- `ai_agent`
- `medication`
- `nutrition`
- `health_tracking`
- `wearables`
- `doctors`
- `appointments`
- `care_management`
- `preventive_health`
- `dashboard`
- `advanced_intelligence`

Each module contains `routes/`, `schemas/`, `services/`, `repositories/`, and `models/`.
These are architectural boundaries, not a requirement to create a separate microservice.

## Development conventions
1. Keep HTTP request/response handling in routes.
2. Put validation and transport models in schemas.
3. Put business rules in services.
4. Put database queries in repositories.
5. Keep SQLAlchemy models in the module that owns the data.
6. Keep shared settings, auth primitives, logging and DB session management in shared infrastructure.
7. Add tests alongside every meaningful feature.
8. Do not store raw medical documents in the relational database; store object references and metadata.
9. Enforce authorization and consent at every sensitive data boundary.
10. Treat AI output as assistive, not as a diagnosis or a replacement for a licensed clinician.

## Environment and database
The app can start without a database connection. Configure `DATABASE_URL` when you are ready to connect PostgreSQL.
For async PostgreSQL, use a URL such as:
`postgresql+asyncpg://postgres:password@localhost:5432/healthcare_db`

## Optional AI dependencies
AI packages are intentionally separated into `requirements-ai.txt`. Install them only when needed:
```bash
pip install -r requirements-ai.txt
```

## Important
This is a maintainable starter scaffold, not a complete healthcare product. Authentication, clinical workflows, AI tools, integrations, privacy controls, and production deployment must be implemented and tested before real patient data is used.
