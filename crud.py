from sqlalchemy.orm import Session
from models import Skill
from schemas import SkillCreate, SkillUpdate


def create_skill(db: Session, skill: SkillCreate):
    """Create a new Skill record.

    FastAPI convention:
      - CRUD functions are implemented outside path operations,
        typically in a `crud.py` module.
      - Path operation functions call these CRUD helpers.

    Args:
      db (Session): SQLAlchemy DB session from dependency injection.
      skill (SkillCreate): Pydantic schema with skill fields.

    Returns:
      Skill: SQLAlchemy model object newly created and refreshed.
    """
    # Instantiate the ORM model from the request body dict
    db_skill = Skill(**skill.dict())
    db.add(db_skill)          # Stage for insert
    db.commit()               # Commit transaction to persist changes
    db.refresh(db_skill)      # Refresh to get generated fields (e.g., id)
    return db_skill


def get_skills(db: Session):
    """Return all skills.

    Args:
      db (Session): SQLAlchemy session object.

    Returns:
      list[Skill]: All Skill records from the database.
    """
    # Query for all rows in skills table
    return db.query(Skill).all()


def get_skill(db: Session, skill_id: int):
    """Return a single skill by primary key.

    Args:
      db (Session): SQLAlchemy session object.
      skill_id (int): The primary key of the skill to retrieve.

    Returns:
      Skill | None: Skill model instance if found, else None.
    """
    return db.query(Skill).filter(Skill.id == skill_id).first()


def update_skill(db: Session, skill_id: int, skill: SkillUpdate):
    """Update existing skill by ID.

    Args:
      db (Session): Database session.
      skill_id (int): ID of existing skill.
      skill (SkillUpdate): Pydantic schema with fields to update.

    Returns:
      Skill | None: Updated Skill if exists, else None.
    """
    db_skill = get_skill(db, skill_id)
    if not db_skill:
        # Nothing to update when record does not exist
        return None

    # Only set provided fields (partial update semantics)
    for key, value in skill.dict(exclude_unset=True).items():
        setattr(db_skill, key, value)

    db.commit()               # Persist updates
    db.refresh(db_skill)      # Refresh the object with current DB state
    return db_skill


def delete_skill(db: Session, skill_id: int):
    """Delete a skill by ID.

    Args:
      db (Session): Database session.
      skill_id (int): ID of skill to delete.

    Returns:
      Skill | None: Deleted Skill instance if existed, else None.
    """
    db_skill = get_skill(db, skill_id)
    if not db_skill:
        # Safe handling of non-existent resources
        return None

    db.delete(db_skill)       # Remove from session
    db.commit()               # Persist delete
    return db_skill
