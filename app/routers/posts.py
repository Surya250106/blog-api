from typing import List, Optional
from fastapi import APIRouter, Depends, status, Response
from app.schemas.post import PostCreate, PostUpdate, PostResponse, PostWithAuthorResponse
from app.services.post_service import PostService
from app.dependencies import get_post_service

router = APIRouter(prefix="/posts", tags=["posts"])

@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=PostResponse
)
def create_post(
    post_data: PostCreate,
    post_service: PostService = Depends(get_post_service)
):
    """
    Create a new post. Validates author_id existence.
    """
    return post_service.create_post(post_data)

@router.get(
    "",
    response_model=List[PostWithAuthorResponse]
)
def get_posts(
    author_id: Optional[int] = None,
    post_service: PostService = Depends(get_post_service)
):
    """
    Retrieve a list of all posts. Supports filtering by author_id.
    Eager-loads author profiles to avoid N+1 query overhead.
    """
    return post_service.get_all_posts(author_id=author_id)

@router.get(
    "/{id}",
    response_model=PostWithAuthorResponse
)
def get_post(
    id: int,
    post_service: PostService = Depends(get_post_service)
):
    """
    Retrieve a single post by id. Eager-loads its associated author.
    """
    return post_service.get_post_by_id(id)

@router.put(
    "/{id}",
    response_model=PostResponse
)
def update_post(
    id: int,
    post_data: PostUpdate,
    post_service: PostService = Depends(get_post_service)
):
    """
    Update a post's title and/or content. Returns 404 if not found.
    """
    return post_service.update_post(id, post_data)

@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_post(
    id: int,
    post_service: PostService = Depends(get_post_service)
):
    """
    Delete a post by id. Returns 404 if not found.
    """
    post_service.delete_post(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
