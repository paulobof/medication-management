"""Dependency injection wiring for FastAPI."""

from typing import Annotated

from fastapi import Depends
from sqlmodel import Session

from app.infrastructure.database.connection import get_engine
from app.infrastructure.repositories import (
    SqlModelLocationRepository,
    SqlModelMedicationRepository,
    SqlModelPrescriptionRepository,
    SqlModelStockRepository,
    SqlModelUserRepository,
)


def get_session():
    """Yield a database session."""
    with Session(get_engine()) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def get_user_repository(session: SessionDep) -> SqlModelUserRepository:
    return SqlModelUserRepository(session)


def get_medication_repository(session: SessionDep) -> SqlModelMedicationRepository:
    return SqlModelMedicationRepository(session)


def get_location_repository(session: SessionDep) -> SqlModelLocationRepository:
    return SqlModelLocationRepository(session)


def get_prescription_repository(session: SessionDep) -> SqlModelPrescriptionRepository:
    return SqlModelPrescriptionRepository(session)


def get_stock_repository(session: SessionDep) -> SqlModelStockRepository:
    return SqlModelStockRepository(session)


UserRepoDep = Annotated[SqlModelUserRepository, Depends(get_user_repository)]
MedicationRepoDep = Annotated[SqlModelMedicationRepository, Depends(get_medication_repository)]
LocationRepoDep = Annotated[SqlModelLocationRepository, Depends(get_location_repository)]
PrescriptionRepoDep = Annotated[
    SqlModelPrescriptionRepository, Depends(get_prescription_repository)
]
StockRepoDep = Annotated[SqlModelStockRepository, Depends(get_stock_repository)]
