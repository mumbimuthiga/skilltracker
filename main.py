"""FastAPI application definition for skill tracker endpoints.

This module defines request/response models, dependencies, and routes.
The business logic is delegated to `crud.py` to keep the API layer thin.
"""

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud
from database import engine, Base, get_db


# Create database tables based on model metadata.
# This is safe in development; for production you may use Alembic migrations.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Skills Tracker API")


@app.get("/", summary="Health check endpoint", tags=["root"])
def root():
    """Root endpoint for API health and connectivity check.

    Returns a simple JSON message so clients can verify the app is running.
    """
    return {"message": "Skills Tracker Collection API is running"}


@app.post("/skills", response_model=schemas.SkillOut, summary="Create skill")
def create_skill(skill: schemas.SkillCreate, db: Session = Depends(get_db)):
    """Create a new skill record.

    Args:
      skill (schemas.SkillCreate): validated request body.
      db (Session): SQLAlchemy session injected by dependency.

    Returns:
      schemas.SkillOut: newly created skill project returned in response model.
    """
    return crud.create_skill(db, skill)


@app.get("/skills", response_model=list[schemas.SkillOut], summary="List skills")
def get_skills(db: Session = Depends(get_db)):
    """Retrieve all skills from database.

    Args:
      db (Session): SQLAlchemy session injected by dependency.

    Returns:
      list[schemas.SkillOut]: list of skills.
    """
    return crud.get_skills(db)