# 📌 Import FastAPI (main framework)
from fastapi import FastAPI, Depends, HTTPException

# 📌 Import Session type from SQLAlchemy (for DB typing)
from sqlalchemy.orm import Session

# 📌 Import your local modules
import models, schemas, crud

# 📌 Import database tools (engine, Base, session dependency)
from database import engine, Base, get_db


# 📌 This creates all tables in the database automatically
# If tables already exist, it will NOT recreate them
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Skills Tracker API")

# 📌 Root endpoint (test to see if API is working
@app.get("/")
def test():
    return {"message":"This is the Skills Tracker Collection Api"}

# 📌 Create a new skill
@app.post("/skills", response_model=schemas.SkillOut)
def create_skill(skill: schemas.SkillCreate, db: Session = Depends(get_db)):
    return crud.create_skill(db, skill)

# READ ALL
@app.get("/skills", response_model=list[schemas.SkillOut])
def get_skills(db: Session = Depends(get_db)):
    return crud.get_skills(db)