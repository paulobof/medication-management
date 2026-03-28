"""Use case: adjust stock quantity."""

from app.application.dtos.stock_dto import AdjustStockDTO, StockOutputDTO
from app.domain.entities.stock import Stock
from app.domain.repositories.stock_repository import StockRepository


class AdjustStock:
    """Adjusts stock quantity (increment or decrement)."""

    def __init__(self, repository: StockRepository) -> None:
        self._repository = repository

    def execute(self, dto: AdjustStockDTO) -> StockOutputDTO:
        stock = self._repository.get_by_medication(dto.medication_id)
        if not stock:
            stock = Stock(medication_id=dto.medication_id)

        if dto.amount >= 0:
            stock.increment(dto.amount)
        else:
            stock.decrement(abs(dto.amount))

        saved = self._repository.save(stock)
        return StockOutputDTO(
            id=saved.id,
            medication_id=saved.medication_id,
            current_quantity=saved.current_quantity,
            unit=saved.unit,
            last_purchase_date=saved.last_purchase_date,
            last_purchase_quantity=saved.last_purchase_quantity,
        )
