"""Repository protocol for Stock entity."""

from typing import Protocol

from app.domain.entities.stock import Stock


class StockRepository(Protocol):
    """Abstract repository for Stock persistence."""

    def get_by_id(self, stock_id: str) -> Stock | None: ...

    def get_by_medication(self, medication_id: str) -> Stock | None: ...

    def list_all(self) -> list[Stock]: ...

    def save(self, stock: Stock) -> Stock: ...

    def delete(self, stock_id: str) -> None: ...
