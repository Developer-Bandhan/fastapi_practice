from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello FastAPI"}
    
def test_get_book_found():
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "Clean Code"}
    
    
def test_get_book_not_found():
    response = client.get("/books/99")
    assert response.status_code == 404
    
def test_get_book_invalid_id():
    response = client.get("/books/0")
    assert response.status_code == 422
    
def test_search_books():
    response = client.get("/books", params={"search": "python"})
    assert response.status_code == 200
    assert response.json() == [{"id": 2, "title": "Fluent Python"}]
    
    
def test_search_with_no_match_returns_empty_list():
    response = client.get("/books", params={"search": "java"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Book not found"}
    
def test_limit_must_be_at_least_one():
    response = client.get("/books", params={"limit": -1})
    assert response.status_code == 422
    
    
def test_create_book():
    response = client.post("/books", json={"title": "Refactoring"})
    assert response.status_code == 201