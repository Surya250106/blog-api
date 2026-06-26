from typing import List
from fastapi import APIRouter, Depends, status, Response
from app.schemas.author import AuthorCreate, AuthorUpdate, AuthorResponse
from app.schemas.post import PostResponse
from app.services.author_service import AuthorService
from app.dependencies import get_author_service

router = APIRouter(prefix="/authors", tags=["authors"])

@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=AuthorResponse
)
def create_author(
    author_data: AuthorCreate,
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Create a new author. Checks for duplicate emails.
    """
    return author_service.create_author(author_data)

@router.get(
    "",
    response_model=List[AuthorResponse]
)
def get_authors(
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Retrieve a list of all authors.
    """
    return author_service.get_all_authors()

@router.get(
    "/{id}",
    response_model=AuthorResponse
)
def get_author(
    id: int,
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Retrieve details for a single author. Returns 404 if not found.
    """
    return author_service.get_author_by_id(id)

@router.put(
    "/{id}",
    response_model=AuthorResponse
)
def update_author(
    id: int,
    author_data: AuthorUpdate,
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Update an author's name or email. Performs partial updates. Returns 404 if missing.
    """
    return author_service.update_author(id, author_data)

@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_author(
    id: int,
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Delete an author. Automatically deletes related posts at database level.
    """
    author_service.delete_author(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.get(
    "/{id}/posts",
    response_model=List[PostResponse]
)
def get_author_posts(
    id: int,
    author_service: AuthorService = Depends(get_author_service)
):
    """
    Retrieve all posts for a specific author. Returns 404 if the author does not exist.
    """
    return author_service.get_author_posts(id)
