from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, String, func
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.shared.base import Base

if TYPE_CHECKING:
    from app.features.schoolclass.models import SchoolClass
    from app.features.documents.models import Document


def _enum(enum_cls, name):
    # Stocké en VARCHAR + CHECK (pas de type ENUM PostgreSQL).
    return SAEnum(
        enum_cls,
        name=name,
        native_enum=False,
        create_constraint=True,
        length=30,
        values_callable=lambda e: [m.value for m in e],
    )


class Role(StrEnum):
    STUDENT = "student"
    TEACHER = "teacher"


class User(Base):
    # "user" est un mot réservé de PostgreSQL : la table s'appelle "users".
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    lastname: Mapped[str] = mapped_column(String(100))
    firstname: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    role: Mapped[Role] = mapped_column(_enum(Role, "role"), default=Role.STUDENT)
    # Null pour un formateur ou un admin, qui n'appartiennent à aucune classe.
    class_id: Mapped[int | None] = mapped_column(
        ForeignKey("classes.id", ondelete="SET NULL"), index=True
    )
    is_admin: Mapped[bool] = mapped_column(
        Boolean, default=False, server_default="false"
    )

    school_class: Mapped[SchoolClass | None] = relationship(back_populates="students")
    documents: Mapped[list[Document]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
