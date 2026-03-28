"""Value object for medication dosage."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dosage:
    """Represents a medication dosage (value + unit).

    Examples: 50mg, 1 comprimido, 10ml, 2 gotas.
    """

    value: float
    unit: str

    def __post_init__(self) -> None:
        if self.value <= 0:
            raise ValueError(f"Dosage value must be positive, got {self.value}")
        if not self.unit.strip():
            raise ValueError("Dosage unit cannot be empty")

    def __str__(self) -> str:
        if self.value == int(self.value):
            return f"{int(self.value)} {self.unit}"
        return f"{self.value} {self.unit}"
