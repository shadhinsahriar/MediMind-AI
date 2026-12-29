"""Alembic migration environment.

Configure target_metadata and database URL when the SQLAlchemy models and
database settings are ready.
"""
from app.db.base import Base

target_metadata = Base.metadata
