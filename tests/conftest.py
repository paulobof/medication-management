"""Shared test fixtures."""

import pytest
from sqlmodel import Session, SQLModel, create_engine

from app.infrastructure.database.connection import reset_engine


@pytest.fixture
def db_session():
    """Create an in-memory SQLite database session for testing."""
    engine = create_engine("sqlite:///:memory:")

    from app.infrastructure.database.models import (  # noqa: F401
        LocationModel,
        MedicationModel,
        PrescriptionModel,
        StockModel,
        UserModel,
    )

    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    reset_engine()
