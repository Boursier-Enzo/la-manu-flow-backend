# LaManuFlow — API

Socle technique de l'API LaManuFlow. L'architecture et les outils sont en place ; le code métier reste à écrire.

## Stack

- Python 3.12, dépendances gérées avec [uv](https://docs.astral.sh/uv/)
- FastAPI
- SQLAlchemy 2 (ORM) avec le pilote psycopg 3
- Alembic (migrations)
- PostgreSQL 17
- Docker Compose

## Prérequis

- Docker Desktop, pour lancer le projet
- uv, pour les commandes lancées depuis la machine (dépendances, migrations, lint, tests)

## Démarrer

```bash
docker compose up -d
```

Cette commande construit l'image, démarre PostgreSQL, applique les migrations puis lance l'API.

- API : http://localhost:8000
- Documentation interactive : http://localhost:8000/docs

Le code de `app/` est rechargé à chaque modification. L'image est reconstruite à chaque `up`, donc aussi après l'ajout d'une dépendance.

| Commande | Effet |
| --- | --- |
| `docker compose ps` | État des services |
| `docker compose logs -f api` | Logs de l'API (à consulter si elle ne répond pas) |
| `docker compose down` | Arrête la stack et conserve les données |
| `docker compose down -v` | Arrête la stack et **supprime la base** |

## Configuration

Pour lancer des commandes `uv run` depuis la machine, il faut un fichier `.env` :

```bash
cp .env.example .env
```

| Variable | Rôle |
| --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Identifiants de la base créée par Docker Compose |
| `DATABASE_URL` | Connexion utilisée par les commandes lancées depuis la machine (`localhost`) |

Sans `.env`, Docker Compose utilise des identifiants de développement par défaut. Ne pas les utiliser en production.

PostgreSQL n'applique les identifiants qu'à la création de la base. Pour les changer ensuite, il faut la recréer avec `docker compose down -v`, ce qui efface les données.

`.env` ne doit jamais être commité.

## Architecture

```text
app/
├── main.py              # crée l'app FastAPI et branche les routers
├── models_registry.py   # importe les modèles, pour Alembic
├── core/                # technique, sans logique métier
│   ├── config.py        # variables d'environnement
│   ├── database.py      # engine, session, get_db
│   ├── security.py      # à écrire : hash, JWT
│   └── exceptions.py    # à écrire
├── shared/              # réutilisé par plusieurs features
│   ├── base.py          # Base SQLAlchemy
│   └── pagination.py    # à écrire
└── features/
    └── auth/
        ├── router.py        # endpoints HTTP (router vide)
        ├── schemas.py       # à écrire : entrées et sorties Pydantic
        ├── service.py       # à écrire : règles métier
        └── dependencies.py  # à écrire : get_current_user, require_role
migrations/              # Alembic
tests/                   # miroir de app/
```

### Ajouter une feature

1. Créer `app/features/<nom>/` avec un `__init__.py`, puis les fichiers utiles : `router.py`, `schemas.py`, `service.py`, `repository.py` (requêtes SQL), `models.py` (tables).
2. Brancher le router dans `app/main.py`.
3. Importer les modèles dans `app/models_registry.py`.

## Base de données et migrations

Les modèles héritent de `Base` (`app/shared/base.py`). La dépendance `get_db` (`app/core/database.py`) ouvre une session par requête. Elle ne fait pas de `commit` : c'est au code métier de l'appeler.

Après avoir créé ou modifié un modèle, avec la stack démarrée et un `.env` en place :

```bash
uv run alembic upgrade head
uv run alembic revision --autogenerate -m "description du changement"
uv run alembic upgrade head
```

Relisez toujours le fichier généré dans `migrations/versions/` avant de l'appliquer : un renommage de colonne est par exemple détecté comme une suppression suivie d'un ajout.

Pour annuler la dernière migration :

```bash
uv run alembic downgrade -1
```

## Développement

```bash
uv sync                  # installe l'environnement local
uv add <paquet>          # ajoute une dépendance
uv run ruff check .      # lint
uv run ruff format .     # formatage
uv run pytest            # tests
```

Aucun test n'est encore écrit : `pytest` l'indique et se termine avec le code 5.

## Git et revue

Mêmes règles que le front [la-manu-flow-frontend](https://github.com/Boursier-Enzo/la-manu-flow-frontend).

- Branches : `main` (stable), `develop` (intégration), `feature/<module>-<sujet>`.
- Messages de commit au format Conventional Commits, en anglais : `<type>(<scope>): <description>`.
- Types usuels : `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, `chore`.
- Ouvrez une PR vers `develop` et faites relire les changements.
- `main` et `develop` sont à protéger avec le ruleset `.github/rulesets/main-develop.json` : PR obligatoire, une approbation, conversations résolues, CI réussie, ni suppression ni push forcé.
- La CI (`.github/workflows/ci.yml`) lance les tests, le lint et le build de l'image Docker.
