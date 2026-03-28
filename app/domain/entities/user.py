"""User entity — a household member who takes medications."""

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class User:
    """A person in the household who takes medications.

    Attributes:
        id: Unique identifier (UUID).
        name: Full name.
        nickname: Short name / apelido.
        phone: WhatsApp phone number (e.g., +5511999999999).
        active: Whether the user is active.
    """

    name: str
    nickname: str
    phone: str
    id: str = field(default_factory=lambda: str(uuid4()))
    active: bool = True
