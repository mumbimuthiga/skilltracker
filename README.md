# Skills Tracker API

A small FastAPI app with SQLAlchemy and SQLite for managing skills.

## Features

- Create skills (name, level, description, organisation)
- List skills
- Persistent storage via SQLite
- Clear separation: `database.py`, `models.py`, `schemas.py`, `crud.py`, `main.py`

## Project structure

- `main.py`: FastAPI endpoints
- `crud.py`: Create/Read/Update/Delete DB operations
- `models.py`: SQLAlchemy ORM definitions
- `schemas.py`: Pydantic request/response models
- `database.py`: SQLAlchemy engine and session
- `skills.db`: local SQLite database (ignored in .gitignore)

## Setup

1. Create venv

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

2. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

3. Start FastAPI

```bash
uvicorn main:app --reload
```

4. Open docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API endpoints

- `GET /` - health check
- `POST /skills` - create skill
- `GET /skills` - list skills

### POST /skills

Request body schema:

```json
{
  "name": "Python",
  "level": "Intermediate",
  "description": "Modern Python developer",
  "organisation": "OpenAI"
}
```

Response contains created skill with `id`.

## Notes

- DB auto-migration with `Base.metadata.create_all(bind=engine)` in `main.py`.
- For production use, adopt Alembic for migrations, environment variables for config, and robust error handling.
