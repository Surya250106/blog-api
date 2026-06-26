from typing import List, Optional
from app.models.author import Author
from app.repositories.author_repository import AuthorRepository
from app.repositories.post_repository import PostRepository
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.exceptions.handlers import EntityNotFoundException, DuplicateEmailException

class AuthorService:
    """
    Service layer handling business logic for Authors.
    """
    def __init__(self, author_repo: AuthorRepository, post_repo: PostRepository):
        self.author_repo = author_repo
        self.post_repo = post_repo

    def create_author(self, author_data: AuthorCreate) -> Author:
        """
        Creates a new author. Checks for duplicate email and raises DuplicateEmailException (409) if found.
        """
        existing = self.author_repo.get_by_email(author_data.email)
        if existing:
            raise DuplicateEmailException("Email already registered")
        
        new_author = Author(
            name=author_data.name,
            email=author_data.email
        )
        return self.author_repo.create(new_author)

    def get_all_authors(self) -> List[Author]:
        """
        Lists all authors.
        """
        return self.author_repo.get_all()

    def get_author_by_id(self, author_id: int) -> Author:
        """
        Retrieves a single author or raises EntityNotFoundException (404) if not found.
        """
        author = self.author_repo.get_by_id(author_id)
        if not author:
            raise EntityNotFoundException("Author not found")
        return author

    def update_author(self, author_id: int, author_data: AuthorUpdate) -> Author:
        """
        Partially updates an author. Checks duplicate emails and existence, returning updated object.
        """
        author = self.get_author_by_id(author_id)
        
        update_dict = author_data.model_dump(exclude_unset=True)
        
        # Check duplicate email if it is being modified
        if "email" in update_dict and update_dict["email"] != author.email:
            existing = self.author_repo.get_by_email(update_dict["email"])
            if existing:
                raise DuplicateEmailException("Email already registered")
        
        return self.author_repo.update(author, update_dict)

    def delete_author(self, author_id: int) -> None:
        """
        Deletes an author, raising EntityNotFoundException (404) if not found.
        Cascade delete of related posts is handled at the DB constraint layer.
        """
        author = self.get_author_by_id(author_id)
        self.author_repo.delete(author)

    def get_author_posts(self, author_id: int):
        """
        Gets all posts for an author. Raises EntityNotFoundException (404) if the author doesn't exist.
        """
        # Ensure author exists first
        self.get_author_by_id(author_id)
        # Fetch posts
        return self.post_repo.get_by_author_id(author_id)
