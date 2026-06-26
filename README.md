# Blog Platform REST API

A production-quality REST API for a Blog Platform built with **FastAPI**, **SQLAlchemy ORM**, **Alembic migrations**, and **PostgreSQL**.

The system is designed following a **Layered Architecture (Clean Architecture)** pattern:
`Client -> Router -> Service -> Repository -> Database`

---

## Architecture Diagram

```mermaid
graph TD
    Client[HTTP Client] <--> Routers[Routers / Presentation Layer]
    Routers <--> Services[Services / Business Logic Layer]
    Services <--> Repositories[Repositories / Data Access Layer]
    Repositories <--> DB[(PostgreSQL Database)]
```

---

## Entity Relationship (ER) Diagram

```mermaid
erDiagram
    authors {
        integer id PK
        varchar name "NOT NULL"
        varchar email "UNIQUE, NOT NULL"
    }
    posts {
        integer id PK
        varchar title "NOT NULL"
        text content "NOT NULL"
        integer author_id FK "ON DELETE CASCADE, NOT NULL"
    }
    authors ||--o{ posts : "has many"
```

---

## Features

- **Centralized Layered Design**: Separates routing, service orchestration, database querying, and database configuration.
- **Strict Data Validation**: Utilizes **Pydantic v2** with custom validators to check email formatting, data types, and prevent empty or whitespace-only inputs.
- **Eager Loading Performance**: Addresses the **N+1 queries problem** by using SQLAlchemy `joinedload` on post queries, ensuring single-query fetches.
- **Centralized Exception System**: Global exception mapping transforms validation issues, resource conflicts, and not found cases into unified JSON error payloads (`{"detail": "..."}`) with correct HTTP status codes (e.g. mapping schema errors to `400 Bad Request` instead of `422`).
- **Cascade Deletes**: Automatically purges related posts when an author is removed, enforced at the database layer.
- **Alembic Migrations**: Full schema change management.
- **Docker Compose**: Ready to run with a single command.
- **Interactive Swagger & ReDoc Documentation**: Automated route documentation generated at `/docs` and `/redoc`.

---

## Directory Structure

```text
blog-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI Application Entry
│   ├── database.py        # SQLAlchemy Connection, Engines, Sessions
│   ├── dependencies.py    # Dependency Injection Factory Configuration
│   ├── config.py          # Pydantic Settings Configurations
│   │
│   ├── models/            # SQLAlchemy Database Models
│   │      __init__.py
│   │      author.py
│   │      post.py
│   │
│   ├── schemas/           # Pydantic Validation & Serialization Schemas
│   │      author.py
│   │      post.py
│   │
│   ├── routers/           # FastAPI Routing Handlers
│   │      authors.py
│   │      posts.py
│   │
│   └── services/          # Business Logic Layers
│   │      author_service.py
│   │      post_service.py
│   │
│   └── repositories/      # Data Access Layers
│          author_repository.py
│          post_repository.py
│   │
│   └── exceptions/        # Centralized Handlers & Exceptions
│          handlers.py
│
├── migrations/            # Alembic Migration Scripts
│
├── tests/                 # Pytest Test Suites
│      conftest.py
│      test_authors.py
│      test_posts.py
│
├── requirements.txt       # Python Project Dependencies
├── alembic.ini            # Alembic Database Configuration File
├── Dockerfile             # Container Construction Recipe
├── docker-compose.yml     # Compose Orchestration Configuration
├── .env.example           # Reference Settings Template
├── .env                  # Active Local Environment File
└── README.md              # Project Documentation
```

---

## Installation & Setup

### Environment Variables

Create a `.env` file in the root directory (based on `.env.example`):

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/blogdb
PORT=8000
```

### Running with Docker Compose (Recommended)

To start the database and the API with a single command:

```bash
docker-compose up --build
```

The database container will start, run health checks, apply Alembic migrations, and the FastAPI application will become accessible at `http://localhost:8000`.

### Running Locally (Manual Setup)

1. **Prerequisites**: Python 3.12, PostgreSQL.
2. **Create a Virtual Environment**:
   ```bash
   py -3.12 -m venv venv
   # Or on macOS/Linux: python3.12 -m venv venv
   ```
3. **Activate the Environment**:
   - Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
   - Windows (CMD): `.\venv\Scripts\activate.bat`
   - macOS/Linux: `source venv/bin/activate`
4. **Install Dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
5. **Run Alembic Migrations**:
   ```bash
   alembic upgrade head
   ```
6. **Start the Uvicorn Server**:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

---

## Running Tests

Automated testing is configured using **pytest** against an isolated in-memory SQLite database.

Run the tests with the following command:

```bash
python -m pytest -v
```

All 17 test cases check creation, updates, deletes, errors, cascade deletions, and query optimization filters.

---

## API Documentation & Examples

Interactive API documentation is hosted at:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### Authors Endpoints

#### Create Author
- **Method**: `POST`
- **Path**: `/authors`
- **Request Body**:
  ```json
  {
    "name": "John Doe",
    "email": "john@gmail.com"
  }
  ```
- **Response (201 Created)**:
  ```json
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@gmail.com"
  }
  ```
- **Error (409 Conflict - Duplicate Email)**:
  ```json
  {
    "detail": "Email already registered"
  }
  ```
- **Error (400 Bad Request - Validation Failure)**:
  ```json
  {
    "detail": "name: name must not be empty or whitespace only"
  }
  ```

#### List Authors
- **Method**: `GET`
- **Path**: `/authors`
- **Response (200 OK)**:
  ```json
  [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@gmail.com"
    }
  ]
  ```

#### Get Single Author
- **Method**: `GET`
- **Path**: `/authors/{id}`
- **Response (200 OK)**:
  ```json
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@gmail.com"
  }
  ```
- **Response (404 Not Found)**:
  ```json
  {
    "detail": "Author not found"
  }
  ```

#### Update Author (Partial)
- **Method**: `PUT`
- **Path**: `/authors/{id}`
- **Request Body**:
  ```json
  {
    "name": "Johnathan Doe"
  }
  ```
- **Response (200 OK)**:
  ```json
  {
    "id": 1,
    "name": "Johnathan Doe",
    "email": "john@gmail.com"
  }
  ```

#### Delete Author
- **Method**: `DELETE`
- **Path**: `/authors/{id}`
- **Response (204 No Content)**
- **Behavior**: Deleting an author triggers a cascade delete which automatically cleans up all posts created by them at the database engine layer.

#### Get Author's Posts
- **Method**: `GET`
- **Path**: `/authors/{id}/posts`
- **Response (200 OK)**:
  ```json
  [
    {
      "id": 1,
      "title": "Post title",
      "content": "Content",
      "author_id": 1
    }
  ]
  ```
- **Response (404 Not Found - Author Missing)**:
  ```json
  {
    "detail": "Author not found"
  }
  ```

---

### Posts Endpoints

#### Create Post
- **Method**: `POST`
- **Path**: `/posts`
- **Request Body**:
  ```json
  {
    "title": "Post title",
    "content": "Content",
    "author_id": 1
  }
  ```
- **Response (201 Created)**:
  ```json
  {
    "id": 1,
    "title": "Post title",
    "content": "Content",
    "author_id": 1
  }
  ```
- **Response (400 Bad Request - Invalid Author ID)**:
  ```json
  {
    "detail": "Invalid author_id"
  }
  ```

#### List Posts (Eager Loads Author, Supports Filtering)
- **Method**: `GET`
- **Path**: `/posts` or `/posts?author_id=1`
- **Response (200 OK)**:
  ```json
  [
    {
      "id": 1,
      "title": "Post title",
      "content": "Content",
      "author_id": 1,
      "author": {
        "name": "Johnathan Doe",
        "email": "john@gmail.com"
      }
    }
  ]
  ```

#### Get Single Post (Eager Loads Author)
- **Method**: `GET`
- **Path**: `/posts/{id}`
- **Response (200 OK)**:
  ```json
  {
    "id": 1,
    "title": "Post title",
    "content": "Content",
    "author_id": 1,
    "author": {
      "name": "Johnathan Doe",
      "email": "john@gmail.com"
    }
  }
  ```

#### Update Post
- **Method**: `PUT`
- **Path**: `/posts/{id}`
- **Request Body**:
  ```json
  {
    "title": "New Title",
    "content": "New Content"
  }
  ```
- **Response (200 OK)**:
  ```json
  {
    "id": 1,
    "title": "New Title",
    "content": "New Content",
    "author_id": 1
  }
  ```

#### Delete Post
- **Method**: `DELETE`
- **Path**: `/posts/{id}`
- **Response (204 No Content)**

---

## Future Improvements

1. **Authentication & Authorization**: Incorporate JWT authorization to restrict POST/PUT/DELETE actions to authenticated authors.
2. **Pagination & Sorting**: Implement skip/limit cursor pagination on `/posts` and `/authors` to handle larger datasets.
3. **Search Indexing**: Add Full-Text search capabilities on Post `title` and `content` columns.
4. **Caching**: Setup Redis cache layers for highly fetched `/posts` routes.
