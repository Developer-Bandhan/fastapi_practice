from fastapi import FastAPI, HTTPException, Path, Query
from typing import Annotated
from pydantic import BaseModel, Field



app = FastAPI()


BOOKS = {
    1: "Clean Code",
    2: "Fluent Python",
    3: "Designing Data-Intensive Applications",
}

class BooksCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    
USERS = {}

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8)
    

class UserPublic(BaseModel):
    id: int
    username: str

@app.get("/")
def root():
    return {"message":"Hello FastAPI"}


@app.get("/health")
def health_check():
    return {"status":"OK"}

@app.get("/books/{book_id}")
def get_book(book_id: Annotated[int, Path(ge=1)]):
    if book_id not in BOOKS:
        raise HTTPException(status_code=404, detail="Book not found.")
    print("DEBUG:", repr(book_id), type(book_id))
    return {"id":book_id, "title": BOOKS[book_id]}


# @app.get("/books")
# def list_books():
#     results = [
#         {"id": book_id, "title": title}
#         for book_id, title in BOOKS.items()
#     ]
#     return results

# @app.get("/books")
# def list_books(limit: int = 10):
#     results = [
#         {"id": book_id, "title": title}
#         for book_id, title in BOOKS.items()
#     ]
#     return results[:limit]


@app.get("/books")
def list_books(
    search: str | None = None, 
    limit: Annotated[int, Query(ge=1, le=100)] = 10
    ):
    results = [
        {"id": book_id, "title": title}
        for book_id, title in BOOKS.items()
        if search is None or search.lower() in title.lower()
    ]
    
    if not results:
        raise HTTPException(status_code=404, detail="Book not found")
    return results[:limit]


@app.post("/books", status_code=201)
def create_book(book: BooksCreate):
    new_id = max(BOOKS, default=0) + 1
    BOOKS[new_id] = book.title
    return {"id": new_id, "title": book.title}


@app.post("/users", status_code=201, response_model=UserPublic)
def create_user(user: UserCreate):
    new_id = max(USERS, default=0) + 1
    USERS[new_id] = {"id": new_id, "username": user.username, "password": user.password}
    return USERS[new_id]