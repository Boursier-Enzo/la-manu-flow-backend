"""Données de développement (l'équivalent des fixtures Doctrine).

uv run python -m app.seed           # remplit la base si elle est vide
uv run python -m app.seed --reset   # vide toutes les tables puis remplit
"""

import argparse

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.features.documents.models import DocumentStatus
from app.features.users.models import Role
from app.models_registry import Base, Document, SchoolClass, User

# (matière, salle ou None si à distance) pour chaque jour de la semaine, lundi -> vendredi.
DWWM_WEEK = [
    ("HTML / CSS", "Salle 101"),
    ("JavaScript", "Salle 101"),
    ("PHP / Symfony", None),
    ("Base de données SQL", "Salle 102"),
    ("Projet fil rouge", "Salle 101"),
]
CDA_WEEK = [
    ("Python / FastAPI", "Salle 201"),
    ("Architecture logicielle", None),
    ("React / Next.js", "Salle 201"),
    ("DevOps / Docker", "Salle 202"),
    ("Projet LaManuFlow", "Salle 201"),
]


def reset(session: Session) -> None:
    tables = ", ".join(f'"{t.name}"' for t in Base.metadata.sorted_tables)
    session.execute(text(f"TRUNCATE {tables} RESTART IDENTITY CASCADE"))


def _user(firstname: str, lastname: str, **kwargs) -> User:
    email = f"{firstname}.{lastname}@lamanu.fr".lower().replace(" ", "-")
    return User(firstname=firstname, lastname=lastname, email=email, **kwargs)


def seed(session: Session) -> None:

    # --- Classes ------------------------------------------------------------
    dwwm = SchoolClass(name="DWWM 2026")
    cda = SchoolClass(name="CDA 2026")
    session.add_all([dwwm, cda])

    # --- Admin et formateurs (sans classe) ----------------------------------
    admin = User(
        firstname="Admin",
        lastname="LaManu",
        email="admin@lamanu.fr",
        role=Role.TEACHER,
        is_admin=True,
    )
    formatrice = _user("Sophie", "Lefebvre", role=Role.TEACHER)
    session.add_all([admin, formatrice])

    # --- Apprenants ---------------------------------------------------------
    students = [
        _user("Mathilde", "Martin", school_class=cda),
        _user("Lucas", "Bernard", school_class=cda),
        _user("Inès", "Moreau", school_class=cda),
        _user("Hugo", "Petit", school_class=dwwm),
        _user("Léa", "Dubois", school_class=dwwm),
        _user("Yanis", "Lambert", school_class=dwwm),
    ]
    session.add_all(students)

    # --- Documents ----------------------------------------------------------
    mathilde, lucas, ines, hugo, *_ = students
    session.add_all(
        [
            Document(
                user=mathilde,
                title="CV",
                file_type="pdf",
                status=DocumentStatus.APPROVED,
            ),
            Document(
                user=mathilde,
                title="Convention d'alternance",
                file_type="pdf",
                status=DocumentStatus.REJECTED,
                comment="La date de début du contrat est manquante.",
            ),
            Document(
                user=mathilde,
                title="Attestation de sécurité sociale",
                file_type="pdf",
            ),
            Document(
                user=lucas,
                title="Pièce d'identité",
                file_type="png",
                status=DocumentStatus.APPROVED,
            ),
            Document(
                user=ines,
                title="CV",
                file_type="pdf",
            ),
            Document(
                user=hugo,
                title="Contrat d'apprentissage",
                file_type="pdf",
            ),
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Remplit la base avec des données de dev.")
    parser.add_argument("--reset", action="store_true", help="vide toutes les tables avant")
    args = parser.parse_args()

    with SessionLocal() as session:
        if args.reset:
            reset(session)
        elif session.scalar(select(func.count()).select_from(User)):
            print("Seed ignoré : la base contient déjà des données (--reset pour la vider).")
            return
        seed(session)
        session.commit()
    print("Base remplie.")


if __name__ == "__main__":
    main()
