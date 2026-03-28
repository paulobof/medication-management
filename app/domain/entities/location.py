"""Location entity — a storage or purchase location."""

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Location:
    """A place where medications are stored or purchased.

    Attributes:
        id: Unique identifier (UUID).
        name: Location name (e.g., "Gaveta 1 Paulo", "Farmácia Popular").
        location_type: Either "storage" (home) or "purchase" (pharmacy).
        address: Optional physical address.
        website: Optional website URL.
        phone: Optional phone number.
        active: Whether the location is active.
    """

    name: str
    location_type: str = "storage"
    address: str = ""
    website: str = ""
    phone: str = ""
    id: str = field(default_factory=lambda: str(uuid4()))
    active: bool = True

    def __post_init__(self) -> None:
        if self.location_type not in ("storage", "purchase"):
            raise ValueError(
                f"location_type must be 'storage' or 'purchase', got '{self.location_type}'"
            )
