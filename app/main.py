from dotenv import load_dotenv
load_dotenv()  # Load environment variables early

from fastapi import FastAPI
from app.routers import authors, posts
from app.exceptions.handlers import register_exception_handlers

# Initialize FastAPI application with Swagger and ReDoc documentation enabled
app = FastAPI(
    title="Blog Platform REST API",
    description="Production-quality REST API using FastAPI, SQLAlchemy, Alembic and PostgreSQL",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Register centralized exception handling middleware/handlers
register_exception_handlers(app)

# Include API routers
app.include_router(authors.router)
app.include_router(posts.router)

@app.get("/", tags=["root"])
def read_root():
    """
    Root endpoint verifying the API is up and running.
    """
    return {"message": "Blog Platform API is running successfully."}
