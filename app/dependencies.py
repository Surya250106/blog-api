from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.author_repository import AuthorRepository
from app.repositories.post_repository import PostRepository
from app.services.author_service import AuthorService
from app.services.post_service import PostService

def get_author_repository(db: Session = Depends(get_db)) -> AuthorRepository:
    """
    Dependency that returns an instance of AuthorRepository.
    """
    return AuthorRepository(db)

def get_post_repository(db: Session = Depends(get_db)) -> PostRepository:
    """
    Dependency that returns an instance of PostRepository.
    """
    return PostRepository(db)

def get_author_service(
    author_repo: AuthorRepository = Depends(get_author_repository),
    post_repo: PostRepository = Depends(get_post_repository)
) -> AuthorService:
    """
    Dependency that returns an instance of AuthorService.
    """
    return AuthorService(author_repo, post_repo)

def get_post_service(
    post_repo: PostRepository = Depends(get_post_repository),
    author_repo: AuthorRepository = Depends(get_author_repository)
) -> PostService:
    """
    Dependency that returns an instance of PostService.
    """
    return PostService(post_repo, author_repo)
