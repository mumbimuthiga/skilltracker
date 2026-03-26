"""SQLAlchemy ORM models for the skills tracker.

The `models` module defines tables (ORM classes) that map to database tables.
These models are used by CRUD operations and returned via FastAPI endpoints
through Pydantic schemas.
"""

from database import Base
from sqlalchemy import Column, Integer, String


class Skill(Base):
    """Database model representing a skill entry."""

    __tablename__ = "skills"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        comment="Primary key for the skills table",
    )
    name = Column(
        String,
        index=True,
        nullable=False,
        comment="Name of the skill (e.g., Python, FastAPI)",
    )
    level = Column(
        String,
        nullable=False,
        comment="Level of proficiency (e.g., Beginner, Intermediate, Advanced)",
    )
    description = Column(
        String,
        nullable=False,
        comment="Detailed description of the skill",
    )
    organisation = Column(
        String,
        nullable=False,
        comment="Associated organisation or group (e.g., Google, Microsoft)",
    )

    def __repr__(self) -> str:
        return f"<Skill id={self.id} name={self.name} level={self.level}>"