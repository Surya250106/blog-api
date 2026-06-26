def test_create_author(client):
    response = client.post(
        "/authors",
        json={"name": "John Doe", "email": "john@gmail.com"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "John Doe"
    assert data["email"] == "john@gmail.com"
    assert "id" in data

def test_create_duplicate_author_email(client):
    client.post(
        "/authors",
        json={"name": "John Doe", "email": "john@gmail.com"}
    )
    response = client.post(
        "/authors",
        json={"name": "Jane Doe", "email": "john@gmail.com"}
    )
    assert response.status_code == 409
    assert response.json()["detail"] == "Email already registered"

def test_get_author_not_found(client):
    response = client.get("/authors/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Author not found"

def test_list_authors(client):
    client.post("/authors", json={"name": "Author 1", "email": "a1@gmail.com"})
    client.post("/authors", json={"name": "Author 2", "email": "a2@gmail.com"})
    
    response = client.get("/authors")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2

def test_update_author(client):
    create_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = create_resp.json()["id"]
    
    # Partial update
    update_resp = client.put(
        f"/authors/{author_id}",
        json={"name": "Johnathan"}
    )
    assert update_resp.status_code == 200
    data = update_resp.json()
    assert data["name"] == "Johnathan"
    assert data["email"] == "john@gmail.com"

def test_update_author_duplicate_email(client):
    client.post("/authors", json={"name": "Jane", "email": "jane@gmail.com"})
    create_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = create_resp.json()["id"]
    
    # Attempt duplicate email update
    update_resp = client.put(
        f"/authors/{author_id}",
        json={"email": "jane@gmail.com"}
    )
    assert update_resp.status_code == 409

def test_delete_author_not_found(client):
    response = client.delete("/authors/999")
    assert response.status_code == 404

def test_delete_author(client):
    create_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = create_resp.json()["id"]
    
    delete_resp = client.delete(f"/authors/{author_id}")
    assert delete_resp.status_code == 204
    
    # Fetching deleted author should return 404
    get_resp = client.get(f"/authors/{author_id}")
    assert get_resp.status_code == 404

def test_nested_route_posts(client):
    # Test getting posts for non-existent author
    response = client.get("/authors/999/posts")
    assert response.status_code == 404
    
    # Test empty posts list
    create_resp = client.post(
        "/authors",
        json={"name": "John", "email": "john@gmail.com"}
    )
    author_id = create_resp.json()["id"]
    posts_resp = client.get(f"/authors/{author_id}/posts")
    assert posts_resp.status_code == 200
    assert posts_resp.json() == []
