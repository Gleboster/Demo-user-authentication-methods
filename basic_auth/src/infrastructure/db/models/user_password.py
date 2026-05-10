from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .user import UserOrm
from .base import Base


class UserPasswordOrm(Base):
    __tablename__ = "user_passwords"

    password_hash: Mapped[str]
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), primary_key=True, index=True)

    user: Mapped[UserOrm] = relationship(viewonly=True)