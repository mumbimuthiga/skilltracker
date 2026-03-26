# 📌 Import tools from SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 📌 This is the location of your database file
# sqlite:/// means we are using SQLite database
# ./skills.db means the file will be created in your project folder
DATABASE_URL = "sqlite:///./skills.db"

# 📌 ENGINE = the connection between your Python app and the database
# Think of it as the "bridge" to the database file
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
# NOTE:
# check_same_thread=False allows FastAPI (which uses multiple threads)
# to safely interact with SQLite

# 📌 SESSIONLOCAL = factory that creates database sessions
# A session is like a "conversation" with the database
SessionLocal = sessionmaker(
    bind=engine,        # connect sessions to our engine (database)
    autoflush=False,    # do not auto-save changes unless we tell it
    autocommit=False    # we must manually commit changes
)

# 📌 BASE = foundation for all database models (tables)
# All your tables (Skill, User, etc.) will inherit from this
Base = declarative_base()

# 📌 FUNCTION: gives each API request its own database session
def get_db():
    # Step 1: create a new session (open connection to DB)
    db = SessionLocal()

    try:
        # Step 2: give the session to FastAPI to use in the request
        yield db

    finally:
        # Step 3: always close the session after request is done
        # This prevents memory leaks and locked connections
        db.close()