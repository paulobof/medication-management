"""Mapper between StockModel and Stock domain entity."""

from app.domain.entities.stock import Stock
from app.infrastructure.database.models.stock_model import StockModel


def to_entity(model: StockModel) -> Stock:
    """Convert a StockModel to a Stock domain entity."""
    return Stock(
        id=model.id,
        medication_id=model.medication_id,
        current_quantity=model.current_quantity,
        unit=model.unit,
        last_purchase_date=model.last_purchase_date,
        last_purchase_quantity=model.last_purchase_quantity,
    )


def to_model(entity: Stock) -> StockModel:
    """Convert a Stock domain entity to a StockModel."""
    return StockModel(
        id=entity.id,
        medication_id=entity.medication_id,
        current_quantity=entity.current_quantity,
        unit=entity.unit,
        last_purchase_date=entity.last_purchase_date,
        last_purchase_quantity=entity.last_purchase_quantity,
    )
