"""DTOs for User operations."""

from pydantic import BaseModel, Field


class CreateUserDTO(BaseModel):
    """Input data for creating a user."""

    name: str = Field(min_length=1)
    nickname: str = Field(min_length=1)
    phone: str = Field(min_length=10)


class UpdateUserDTO(BaseModel):
    """Input data for updating a user."""

    name: str = Field(min_length=1)
    nickname: str = Field(min_length=1)
    phone: str = Field(min_length=10)
    active: bool = True


class UserOutputDTO(BaseModel):
    """Output data for a user."""

    id: str
    name: str
    nickname: str
    phone: str
    active: bool
