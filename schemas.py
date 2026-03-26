"""Pydantic schemas for request/response payloads.

These are used by FastAPI for automatic validation and serialization.
- `SkillCreate` for POST body.
- `SkillUpdate` for PATCH/PUT partial updates.
- `SkillOut` for responses including DB-generated fields.
"""

from pydantic import BaseModel


class SkillBase(BaseModel):
    """Base properties shared across create/read/update schemas."""
    name: str
    level: str
    description: str
    organisation: str


class SkillCreate(SkillBase):
    """Schema for creating a skill."""
    pass


class SkillUpdate(BaseModel):
    """Schema for updating a skill.

    Allows partial updates (any field may be omitted).
    """
    name: str | None = None
    level: str | None = None
    description: str | None = None
    organisation: str | None = None


class SkillOut(SkillBase):
    """Output schema returned from API endpoints."""
    id: int

    class Config:
        # Allows output model to read from ORM objects (db model instances)
        orm_mode = True