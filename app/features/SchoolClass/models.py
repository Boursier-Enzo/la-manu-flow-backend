from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared.base import Base

if TYPE_CHECKING:
    from app.features.users.models import User


class SchoolClass(Base):
    # "class" est un mot réservé en Python : la classe s'appelle SchoolClass.
    __tablename__ = "classes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    students: Mapped[list[User]] = relationship(back_populates="school_class")
