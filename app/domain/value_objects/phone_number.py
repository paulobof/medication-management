"""Value object for WhatsApp phone numbers."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class PhoneNumber:
    """Represents a phone number in WhatsApp format (+5511999999999)."""

    number: str

    def __post_init__(self) -> None:
        cleaned = re.sub(r"[^\d+]", "", self.number)
        if not re.match(r"^\+?\d{10,15}$", cleaned):
            raise ValueError(f"Invalid phone number: '{self.number}'")

    @property
    def whatsapp_id(self) -> str:
        """Return the WAHA chat ID format (number@c.us)."""
        digits = re.sub(r"[^\d]", "", self.number)
        return f"{digits}@c.us"

    def __str__(self) -> str:
        return self.number
