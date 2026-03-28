"""Protocol for notification services (WhatsApp, etc.)."""

from typing import Protocol


class NotificationService(Protocol):
    """Abstract interface for sending notifications."""

    def send_dose_reminder(
        self, phone: str, user_name: str, medication_name: str, dosage: str, location: str
    ) -> bool:
        """Send a dose reminder to a user.

        Args:
            phone: User's phone number.
            user_name: User's name or nickname.
            medication_name: Name of the medication.
            dosage: Dosage description (e.g., "1 comprimido").
            location: Where the medication is stored.

        Returns:
            True if sent successfully.
        """
        ...

    def send_stock_alert(
        self,
        group_id: str,
        medication_name: str,
        remaining: float,
        unit: str,
        days_left: float,
        lead_time_days: int,
    ) -> bool:
        """Send a stock alert to a WhatsApp group.

        Args:
            group_id: WhatsApp group ID.
            medication_name: Name of the medication.
            remaining: Current stock quantity.
            unit: Stock unit.
            days_left: Estimated days until stock runs out.
            lead_time_days: Delivery lead time in days.

        Returns:
            True if sent successfully.
        """
        ...
