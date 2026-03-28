"""Database connection management using SQLModel + SQLite."""

from pathlib import Path

from sqlmodel import Session, SQLModel, create_engine

_DEFAULT_DB_PATH = Path("medication.db")

_engine = None


def get_engine(db_url: str | None = None):
    """Get or create the database engine."""
    global _engine
    if _engine is None:
        url = db_url or f"sqlite:///{_DEFAULT_DB_PATH}"
        _engine = create_engine(url, echo=False)
    return _engine


def create_tables() -> None:
    """Create all database tables."""
    from app.infrastructure.database.models import (  # noqa: F401
        LocationModel,
        MedicationModel,
        PrescriptionModel,
        StockModel,
        UserModel,
    )

    SQLModel.metadata.create_all(get_engine())


def get_session() -> Session:
    """Create a new database session."""
    return Session(get_engine())


def reset_engine() -> None:
    """Reset engine — used for testing."""
    global _engine
    _engine = None
