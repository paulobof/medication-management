"""Use case: send a dose reminder and decrement stock."""

from app.domain.entities.stock import Stock
from app.domain.repositories.location_repository import LocationRepository
from app.domain.repositories.medication_repository import MedicationRepository
from app.domain.repositories.prescription_repository import PrescriptionRepository
from app.domain.repositories.stock_repository import StockRepository
from app.domain.repositories.user_repository import UserRepository
from app.domain.services.notification_service import NotificationService


class SendDoseReminder:
    """Sends a WhatsApp dose reminder and decrements stock."""

    def __init__(
        self,
        notification_service: NotificationService,
        user_repository: UserRepository,
        medication_repository: MedicationRepository,
        prescription_repository: PrescriptionRepository,
        stock_repository: StockRepository,
        location_repository: LocationRepository,
    ) -> None:
        self._notification = notification_service
        self._user_repo = user_repository
        self._med_repo = medication_repository
        self._prescription_repo = prescription_repository
        self._stock_repo = stock_repository
        self._location_repo = location_repository

    def execute(self, prescription_id: str) -> bool:
        """Send reminder for a specific prescription and decrement stock.

        Returns True if the reminder was sent successfully.
        """
        prescription = self._prescription_repo.get_by_id(prescription_id)
        if not prescription or not prescription.active:
            return False

        user = self._user_repo.get_by_id(prescription.user_id)
        medication = self._med_repo.get_by_id(prescription.medication_id)
        if not user or not medication:
            return False

        location_name = ""
        if prescription.storage_location_id:
            location = self._location_repo.get_by_id(prescription.storage_location_id)
            if location:
                location_name = location.name

        dosage_str = f"{prescription.dosage_value:g} {prescription.dosage_unit}"
        sent = self._notification.send_dose_reminder(
            phone=user.phone,
            user_name=user.nickname or user.name,
            medication_name=medication.name,
            dosage=dosage_str,
            location=location_name,
        )

        if sent:
            stock = self._stock_repo.get_by_medication(medication.id)
            if not stock:
                stock = Stock(medication_id=medication.id)
            stock.decrement(prescription.dosage_value)
            self._stock_repo.save(stock)

        return sent
