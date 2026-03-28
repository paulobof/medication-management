"""SQLModel table for User entity."""

from uuid import uuid4

from sqlmodel import Field, SQLModel


class UserModel(SQLModel, table=True):
    """Persistent representation of a User."""

    __tablename__ = "users"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    name: str
    nickname: str
    phone: str
    active: bool = True
