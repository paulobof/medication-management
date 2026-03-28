"""Use case: check stock levels and generate alerts."""

from app.application.dtos.stock_dto import StockForecastOutputDTO
from app.domain.repositories.medication_repository import MedicationRepository
from app.domain.repositories.prescription_repository import PrescriptionRepository
from app.domain.repositories.stock_repository import StockRepository
from app.domain.services.stock_forecast_service import StockForecastService


class CheckStockAlerts:
    """Checks stock levels for all medications and returns forecasts."""

    def __init__(
        self,
        stock_repository: StockRepository,
        medication_repository: MedicationRepository,
        prescription_repository: PrescriptionRepository,
    ) -> None:
        self._stock_repo = stock_repository
        self._med_repo = medication_repository
        self._prescription_repo = prescription_repository
        self._forecast_service = StockForecastService()

    def execute(self, only_alerts: bool = False) -> list[StockForecastOutputDTO]:
        """Check stock for all medications.

        Args:
            only_alerts: If True, only return medications that need reorder.
        """
        medications = self._med_repo.list_all()
        forecasts: list[StockForecastOutputDTO] = []

        for med in medications:
            stock = self._stock_repo.get_by_medication(med.id)
            if not stock:
                continue

            prescriptions = self._prescription_repo.list_active_by_medication(med.id)
            forecast = self._forecast_service.forecast(stock, med, prescriptions)

            if only_alerts and not forecast.needs_reorder:
                continue

            forecasts.append(
                StockForecastOutputDTO(
                    medication_id=med.id,
                    medication_name=med.name,
                    current_quantity=forecast.current_quantity,
                    unit=stock.unit,
                    daily_consumption_rate=forecast.daily_consumption_rate,
                    days_until_empty=forecast.days_until_empty,
                    reorder_date=forecast.reorder_date,
                    needs_reorder=forecast.needs_reorder,
                )
            )

        return forecasts
