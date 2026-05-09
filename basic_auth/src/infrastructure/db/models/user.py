from uuid import UUID

from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(index=True)
    bio: Mapped[str|None]