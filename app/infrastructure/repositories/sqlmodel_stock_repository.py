"""SQLModel implementation of StockRepository."""

from sqlmodel import Session, select

from app.domain.entities.stock import Stock
from app.infrastructure.database.models.stock_model import StockModel
from app.infrastructure.mappers import stock_mapper


class SqlModelStockRepository:
    """Concrete repository for Stock persistence using SQLModel."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, stock_id: str) -> Stock | None:
        """Get a stock entry by ID."""
        model = self._session.get(StockModel, stock_id)
        return stock_mapper.to_entity(model) if model else None

    def get_by_medication(self, medication_id: str) -> Stock | None:
        """Get the stock entry for a given medication."""
        stmt = select(StockModel).where(StockModel.medication_id == medication_id)
        model = self._session.exec(stmt).first()
        return stock_mapper.to_entity(model) if model else None

    def list_all(self) -> list[Stock]:
        """List all stock entries."""
        stmt = select(StockModel)
        models = self._session.exec(stmt).all()
        return [stock_mapper.to_entity(m) for m in models]

    def save(self, stock: Stock) -> Stock:
        """Save (create or update) a stock entry."""
        existing = self._session.get(StockModel, stock.id)
        if existing:
            existing.medication_id = stock.medication_id
            existing.current_quantity = stock.current_quantity
            existing.unit = stock.unit
            existing.last_purchase_date = stock.last_purchase_date
            existing.last_purchase_quantity = stock.last_purchase_quantity
            self._session.add(existing)
        else:
            model = stock_mapper.to_model(stock)
            self._session.add(model)
        self._session.commit()
        return stock

    def delete(self, stock_id: str) -> None:
        """Delete a stock entry by ID."""
        model = self._session.get(StockModel, stock_id)
        if model:
            self._session.delete(model)
            self._session.commit()
