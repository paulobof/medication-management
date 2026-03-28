"""Value object for validated time slots."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TimeSlot:
    """Represents a validated time of day in HH:MM format."""

    hour: int
    minute: int

    def __post_init__(self) -> None:
        if not (0 <= self.hour <= 23):
            raise ValueError(f"Hour must be 0-23, got {self.hour}")
        if not (0 <= self.minute <= 59):
            raise ValueError(f"Minute must be 0-59, got {self.minute}")

    @classmethod
    def from_string(cls, time_str: str) -> "TimeSlot":
        """Parse a time string like '08:00' or '14:30'."""
        parts = time_str.strip().split(":")
        if len(parts) != 2:
            raise ValueError(f"Invalid time format: '{time_str}', expected HH:MM")
        return cls(hour=int(parts[0]), minute=int(parts[1]))

    def __str__(self) -> str:
        return f"{self.hour:02d}:{self.minute:02d}"

    def __lt__(self, other: "TimeSlot") -> bool:
        return (self.hour, self.minute) < (other.hour, other.minute)

    def __le__(self, other: "TimeSlot") -> bool:
        return (self.hour, self.minute) <= (other.hour, other.minute)
