from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Author(Base):
    """
    SQLAlchemy Model for the authors table.
    """
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)

    # One-to-many relationship mapping posts back to the author with cascade deletion
    posts = relationship(
        "Post",
        back_populates="author",
        cascade="all, delete"
    )
