# 📌 Import Base from database.py
# Base is the "foundation" that tells SQLAlchemy this is a table
from database import Base

# 📌 Import column types from SQLAlchemy
from sqlalchemy import Column, Integer, String


# 📌 This class represents a TABLE in your database
# The table name will be "skills"
class Skill(Base):
    # 📌 Name of the table in the database
    __tablename__ = "skills"

    # 📌 id column (primary key = unique identifier for each row)
    id = Column(Integer, primary_key=True, index=True)

    # 📌 name column (example: "Python", "FastAPI")
    name = Column(String, index=True)

    # 📌 level column (Beginner / Intermediate / Advanced)
    level = Column(String)

    # 📌 description column (extra details about the skill)
    description = Column(String)

    #Organisation Column (example: "Google", "Microsoft")
    organisation = Column(String)