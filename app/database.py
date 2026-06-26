from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings

# Support sqlite check_same_thread for testing purposes
connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

# echo=True enables SQL query logging to stdout, ensuring we can verify query plans/counts
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    connect_args=connect_args
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    """
    Dependency function to yield a database session and close it when done.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
