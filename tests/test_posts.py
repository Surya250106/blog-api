def test_create_post(client):
    # Create author first
    author_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = author_resp.json()["id"]

    # Create post associated with author
    post_resp = client.post(
        "/posts",
        json={
            "title": "Post title",
            "content": "Content",
            "author_id": author_id
        }
    )
    assert post_resp.status_code == 201
    data = post_resp.json()
    assert data["title"] == "Post title"
    assert data["content"] == "Content"
    assert data["author_id"] == author_id
    assert "id" in data

def test_create_post_invalid_author_id(client):
    response = client.post(
        "/posts",
        json={
            "title": "Post title",
            "content": "Content",
            "author_id": 999
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid author_id"

def test_get_post(client):
    author_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = author_resp.json()["id"]
    
    post_resp = client.post(
        "/posts",
        json={
            "title": "Title",
            "content": "Content",
            "author_id": author_id
        }
    )
    post_id = post_resp.json()["id"]

    # Fetch post detail
    response = client.get(f"/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Title"
    assert data["author"]["name"] == "John"
    assert data["author"]["email"] == "john@gmail.com"
    # Ensure author nested id is not exposed as per prompt response format spec
    assert "id" not in data["author"]

def test_get_post_not_found(client):
    response = client.get("/posts/999")
    assert response.status_code == 404

def test_update_post(client):
    author_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = author_resp.json()["id"]
    
    post_resp = client.post(
        "/posts",
        json={
            "title": "Title",
            "content": "Content",
            "author_id": author_id
        }
    )
    post_id = post_resp.json()["id"]

    # Update post
    response = client.put(
        f"/posts/{post_id}",
        json={
            "title": "Updated Title",
            "content": "Updated Content"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["content"] == "Updated Content"

def test_delete_post(client):
    author_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = author_resp.json()["id"]
    
    post_resp = client.post(
        "/posts",
        json={
            "title": "Title",
            "content": "Content",
            "author_id": author_id
        }
    )
    post_id = post_resp.json()["id"]

    response = client.delete(f"/posts/{post_id}")
    assert response.status_code == 204
    
    # Try fetching deleted post
    get_resp = client.get(f"/posts/{post_id}")
    assert get_resp.status_code == 404

def test_filter_by_author(client):
    # Setup two authors
    a1 = client.post("/authors", json={"name": "A1", "email": "a1@gmail.com"}).json()["id"]
    a2 = client.post("/authors", json={"name": "A2", "email": "a2@gmail.com"}).json()["id"]

    # Setup posts
    client.post("/posts", json={"title": "T1", "content": "C1", "author_id": a1})
    client.post("/posts", json={"title": "T2", "content": "C2", "author_id": a2})

    # Retrieve all posts for A1
    response = client.get(f"/posts?author_id={a1}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["author_id"] == a1

def test_cascade_delete_verification(client):
    # Create author
    author_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = author_resp.json()["id"]
    
    # Create post
    post_resp = client.post(
        "/posts",
        json={
            "title": "Title",
            "content": "Content",
            "author_id": author_id
        }
    )
    post_id = post_resp.json()["id"]

    # Delete Author
    del_author_resp = client.delete(f"/authors/{author_id}")
    assert del_author_resp.status_code == 204

    # Verify post is cascading deleted
    get_post_resp = client.get(f"/posts/{post_id}")
    assert get_post_resp.status_code == 404
