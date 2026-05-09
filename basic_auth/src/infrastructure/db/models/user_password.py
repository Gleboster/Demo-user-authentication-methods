from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models import Base


class UserPassword(Base):
    __tablename__ = "user_passwords"

    password_hash: Mapped[str]
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)

