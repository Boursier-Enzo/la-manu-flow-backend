"""Importer ici chaque modèle pour qu'Alembic le voie dans Base.metadata."""

from app.features.SchoolClass.models import SchoolClass
from app.features.documents.models import Document
from app.features.users.models import User
from app.shared.base import Base

__all__ = ["Base", "Document", "SchoolClass", "User"]
