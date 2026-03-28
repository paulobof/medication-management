"""Domain-specific exceptions."""


class DomainError(Exception):
    """Base exception for domain errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class EntityNotFoundError(DomainError):
    """Raised when an entity is not found."""


class DuplicateEntityError(DomainError):
    """Raised when attempting to create a duplicate entity."""


class InvalidEntityError(DomainError):
    """Raised when entity data is invalid."""


class StockInsufficientError(DomainError):
    """Raised when stock is insufficient for an operation."""
