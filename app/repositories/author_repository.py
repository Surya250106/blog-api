from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.author import Author

class AuthorRepository:
    """
    Repository class encapsulating database access for the Author entity.
    """
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, author_id: int) -> Optional[Author]:
        """
        Fetch a single Author by their primary key.
        """
        return self.db.query(Author).filter(Author.id == author_id).first()

    def get_by_email(self, email: str) -> Optional[Author]:
        """
        Fetch a single Author by their email address.
        """
        return self.db.query(Author).filter(Author.email == email).first()

    def get_all(self) -> List[Author]:
        """
        Fetch all Authors.
        """
        return self.db.query(Author).all()

    def create(self, author: Author) -> Author:
        """
        Persist a new Author record.
        """
        self.db.add(author)
        self.db.commit()
        self.db.refresh(author)
        return author

    def update(self, author: Author, update_data: dict) -> Author:
        """
        Apply a dictionary of updates to an existing Author.
        """
        for key, value in update_data.items():
            setattr(author, key, value)
        self.db.commit()
        self.db.refresh(author)
        return author

    def delete(self, author: Author) -> None:
        """
        Delete an Author record. This will cascade delete posts at DB level.
        """
        self.db.delete(author)
        self.db.commit()
