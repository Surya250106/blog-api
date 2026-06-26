from typing import List, Optional
from app.models.post import Post
from app.repositories.post_repository import PostRepository
from app.repositories.author_repository import AuthorRepository
from app.schemas.post import PostCreate, PostUpdate
from app.exceptions.handlers import EntityNotFoundException, BadRequestException

class PostService:
    """
    Service layer handling business logic for Posts.
    """
    def __init__(self, post_repo: PostRepository, author_repo: AuthorRepository):
        self.post_repo = post_repo
        self.author_repo = author_repo

    def create_post(self, post_data: PostCreate) -> Post:
        """
        Creates a post. Validates the existence of author_id, raising BadRequestException (400) if invalid.
        """
        author = self.author_repo.get_by_id(post_data.author_id)
        if not author:
            raise BadRequestException("Invalid author_id")
        
        new_post = Post(
            title=post_data.title,
            content=post_data.content,
            author_id=post_data.author_id
        )
        return self.post_repo.create(new_post)

    def get_all_posts(self, author_id: Optional[int] = None) -> List[Post]:
        """
        Lists all posts with eager-loaded authors. Optionally filter by author_id.
        """
        return self.post_repo.get_all(author_id=author_id)

    def get_post_by_id(self, post_id: int) -> Post:
        """
        Retrieves a single post by id or raises EntityNotFoundException (404) if not found.
        """
        post = self.post_repo.get_by_id(post_id)
        if not post:
            raise EntityNotFoundException("Post not found")
        return post

    def update_post(self, post_id: int, post_data: PostUpdate) -> Post:
        """
        Updates an existing post's title and/or content, raising EntityNotFoundException (404) if missing.
        """
        post = self.get_post_by_id(post_id)
        
        update_dict = post_data.model_dump(exclude_unset=True)
        return self.post_repo.update(post, update_dict)

    def delete_post(self, post_id: int) -> None:
        """
        Deletes a post by id, raising EntityNotFoundException (404) if missing.
        """
        post = self.get_post_by_id(post_id)
        self.post_repo.delete(post)
