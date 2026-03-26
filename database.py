"""Database configuration and FastAPI DB session dependency.

This module follows FastAPI best practices for SQLAlchemy setup:
  - one engine per application
  - one session factory (SessionLocal)
  - dependency generator `get_db` for request-scoped sessions

The initialization is intentionally simple for SQLite.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Location and driver string for the SQLite database file.
# - sqlite:/// means SQLite file-based DB
# - ./skills.db creates the database in the project root
DATABASE_URL = "sqlite:///./skills.db"

# Engine initialization: the low-level DB interface.
# - For SQLite in multi-threaded FastAPI, we disable same-thread check.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# SessionLocal is a factory for creating Session instances.
# Each incoming request should get its own Session object.
# - autoflush=False: explicit flush/commit semantics
# - autocommit=False: avoid accidental implicit commits
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

# Base class for ORM models (to be inherited by tables in models.py)
Base = declarative_base()


def get_db():
    """Yield a new SQLAlchemy database session for each request.

    FastAPI integration:
      - Use `db: Session = Depends(get_db)` in path operations.
      - The dependency yields a session and ensures cleanup.

    Yields:
      Session: database session bound to `SessionLocal`.

    Finally:
      closes the session to release resources.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()