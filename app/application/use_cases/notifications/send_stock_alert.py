"""Use case: send stock alerts to WhatsApp group."""

from app.domain.repositories.medication_repository import MedicationRepository
from app.domain.repositories.prescription_repository import PrescriptionRepository
from app.domain.repositories.stock_repository import StockRepository
from app.domain.services.notification_service import NotificationService
from app.domain.services.stock_forecast_service import StockForecastService


class SendStockAlert:
    """Checks all medications and sends alerts for those needing reorder."""

    def __init__(
        self,
        notification_service: NotificationService,
        stock_repository: StockRepository,
        medication_repository: MedicationRepository,
        prescription_repository: PrescriptionRepository,
    ) -> None:
        self._notification = notification_service
        self._stock_repo = stock_repository
        self._med_repo = medication_repository
        self._prescription_repo = prescription_repository
        self._forecast_service = StockForecastService()

    def execute(self, group_id: str) -> int:
        """Check all medications and send alerts for those needing reorder.

        Returns the number of alerts sent.
        """
        if not group_id:
            return 0

        medications = self._med_repo.list_all()
        alerts_sent = 0

        for med in medications:
            stock = self._stock_repo.get_by_medication(med.id)
            if not stock:
                continue

            prescriptions = self._prescription_repo.list_active_by_medication(med.id)
            forecast = self._forecast_service.forecast(stock, med, prescriptions)

            if forecast.needs_reorder:
                sent = self._notification.send_stock_alert(
                    group_id=group_id,
                    medication_name=med.name,
                    remaining=forecast.current_quantity,
                    unit=stock.unit,
                    days_left=forecast.days_until_empty,
                    lead_time_days=med.delivery_lead_time_days,
                )
                if sent:
                    alerts_sent += 1

        return alerts_sent
