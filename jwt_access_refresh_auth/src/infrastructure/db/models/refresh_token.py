from uuid import UUID, uuid4

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
from .user import UserOrm


class RefreshTokenOrm(Base):
    __tablename__ = "refresh_tokens"

    token: Mapped[UUID] = mapped_column(primary_key=True, index=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))

    user: Mapped[UserOrm] = relationship(viewonly=True, lazy="selectin")
