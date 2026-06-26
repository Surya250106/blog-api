from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from app.models.post import Post

class PostRepository:
    """
    Repository class encapsulating database access for the Post entity.
    Includes eager-loading configuration to prevent N+1 query patterns.
    """
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, post_id: int) -> Optional[Post]:
        """
        Fetch a single Post by its primary key, eager-loading the associated Author.
        """
        return (
            self.db.query(Post)
            .options(joinedload(Post.author))
            .filter(Post.id == post_id)
            .first()
        )

    def get_all(self, author_id: Optional[int] = None) -> List[Post]:
        """
        Fetch all Posts, eager-loading associated Authors.
        Optionally filter by author_id.
        """
        query = self.db.query(Post).options(joinedload(Post.author))
        if author_id is not None:
            query = query.filter(Post.author_id == author_id)
        return query.all()

    def get_by_author_id(self, author_id: int) -> List[Post]:
        """
        Fetch all posts belonging to a specific author ID (used for nested route).
        """
        return self.db.query(Post).filter(Post.author_id == author_id).all()

    def create(self, post: Post) -> Post:
        """
        Persist a new Post record.
        """
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post

    def update(self, post: Post, update_data: dict) -> Post:
        """
        Apply a dictionary of updates to an existing Post.
        """
        for key, value in update_data.items():
            setattr(post, key, value)
        self.db.commit()
        self.db.refresh(post)
        return post

    def delete(self, post: Post) -> None:
        """
        Delete a Post record.
        """
        self.db.delete(post)
        self.db.commit()
