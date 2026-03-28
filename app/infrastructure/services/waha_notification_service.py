"""WAHA-based WhatsApp notification service."""

import logging
import os

import httpx

logger = logging.getLogger(__name__)

WAHA_API_URL = os.getenv("WAHA_API_URL", "http://localhost:3002")
WAHA_API_KEY = os.getenv("WAHA_API_KEY", "")
WAHA_SESSION = os.getenv("WAHA_SESSION", "default")


class WahaNotificationService:
    """Sends WhatsApp notifications via WAHA API."""

    def __init__(
        self,
        api_url: str | None = None,
        api_key: str | None = None,
        session: str | None = None,
    ) -> None:
        self._api_url = (api_url or WAHA_API_URL).rstrip("/")
        self._api_key = api_key or WAHA_API_KEY
        self._session = session or WAHA_SESSION

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self._api_key:
            headers["Authorization"] = f"Bearer {self._api_key}"
        return headers

    def _send_message(self, chat_id: str, text: str) -> bool:
        """Send a text message via WAHA API."""
        url = f"{self._api_url}/api/sendText"
        payload = {
            "session": self._session,
            "chatId": chat_id,
            "text": text,
        }
        try:
            response = httpx.post(url, json=payload, headers=self._headers(), timeout=10)
            if response.status_code == 200 or response.status_code == 201:
                logger.info("Message sent to %s", chat_id)
                return True
            logger.warning("WAHA API returned %s: %s", response.status_code, response.text)
            return False
        except httpx.HTTPError as exc:
            logger.error("Failed to send message to %s: %s", chat_id, exc)
            return False

    def send_dose_reminder(
        self,
        phone: str,
        user_name: str,
        medication_name: str,
        dosage: str,
        location: str,
    ) -> bool:
        """Send a dose reminder to a user via WhatsApp."""
        chat_id = self._format_chat_id(phone)
        lines = [
            f"Ola {user_name}! Hora do medicamento:",
            f"*{medication_name}* — {dosage}",
        ]
        if location:
            lines.append(f"Local: {location}")
        lines.append("O estoque sera descontado automaticamente.")
        text = "\n".join(lines)
        return self._send_message(chat_id, text)

    def send_stock_alert(
        self,
        group_id: str,
        medication_name: str,
        remaining: float,
        unit: str,
        days_left: float,
        lead_time_days: int,
    ) -> bool:
        """Send a stock alert to a WhatsApp group."""
        lines = [
            f"*Alerta de Estoque — {medication_name}*",
            f"Restam: {remaining:.1f} {unit}",
            f"Dura aproximadamente {days_left:.0f} dias",
        ]
        if lead_time_days > 0:
            lines.append(f"Prazo de entrega: {lead_time_days} dias")
        lines.append("Providenciar reposicao!")
        text = "\n".join(lines)
        return self._send_message(group_id, text)

    @staticmethod
    def _format_chat_id(phone: str) -> str:
        """Format phone number to WAHA chat ID format."""
        digits = "".join(c for c in phone if c.isdigit())
        if not digits.endswith("@c.us"):
            return f"{digits}@c.us"
        return digits
