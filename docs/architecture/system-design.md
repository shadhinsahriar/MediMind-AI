# System design

## Initial architecture
Use a modular monolith: one FastAPI deployment with explicit business-module boundaries.

## Boundaries
- `modules/`: healthcare business capabilities.
- `ai/`: shared AI infrastructure and orchestration.
- `core/`: cross-cutting configuration, security, logging and errors.
- `db/`: database infrastructure.
- `integrations/`: external provider adapters.

## Dependency rule
Routes call services. Services coordinate repositories and other module interfaces.
Repositories own persistence queries. Avoid circular imports and direct access to
another module's private persistence implementation.
