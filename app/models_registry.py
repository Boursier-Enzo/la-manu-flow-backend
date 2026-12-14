"""Importer ici chaque modèle pour qu'Alembic le voie dans Base.metadata."""

from app.shared.base import Base

__all__ = ["Base"]
