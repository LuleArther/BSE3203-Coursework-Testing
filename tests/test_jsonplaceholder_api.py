import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_list_posts():
    """Test retrieving a list of posts."""
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_single_post_not_found():
    """Test retrieving a non-existent post."""
    response = requests.get(f"{BASE_URL}/posts/999")
    assert response.status_code == 404

def test_create_post():
    """Test creating a new post."""
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "foo"
    assert "id" in data

def test_update_post():
    """Test updating an existing post."""
    payload = {
        "id": 1,
        "title": "updated title",
        "body": "updated body",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "updated title"

def test_delete_post():
    """Test deleting a post."""
    response = requests.delete(f"{BASE_URL}/posts/1")
    assert response.status_code == 200

def test_list_users():
    """Test retrieving a list of users."""
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 10

def test_filter_posts_by_user():
    """Test filtering posts by userId."""
    response = requests.get(f"{BASE_URL}/posts?userId=1")
    assert response.status_code == 200
    data = response.json()
    assert all(post["userId"] == 1 for post in data)
