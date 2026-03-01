from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: float

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating


class Book_Request(BaseModel):
    id: Optional[int] = Field(default=None, description="ID is not needed on create")
    title: str = Field(
        min_length=3, description="Title of the book", example="A new book"
    )
    author: str = Field(
        min_length=1, description="Author name", example="Coding with Ahmad"
    )
    description: str = Field(
        min_length=1,
        max_length=100,
        description="Book description",
        example="A new description of the book",
    )
    rating: float = Field(gt=-1, lt=6, description="Book rating", example=5)


BOOKS = [
    Book(1, "Book One", "Author One", "A great book about adventures.", 4.5),
    Book(2, "Book Two", "Author Two", "Learn amazing programming concepts.", 4.8),
    Book(
        3,
        "Book Three",
        "Author Three",
        "History and culture explained beautifully.",
        4.2,
    ),
    Book(4, "Book Four", "Author Four", "An inspiring self-help book.", 4.7),
    Book(5, "Book Five", "Author Five", "Learn advanced mathematics easily.", 4.3),
    Book(6, "Book Six", "Author Six", "A fantasy adventure full of magic.", 4.9),
]


@app.get("/books", status_code=status.HTTP_200_OK)
async def get_books():
    return BOOKS


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_books(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_book_by_rating(book_rating: int = Query(gt=0, lt=6)):
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_to_return.append(book)
    return books_to_return


@app.post("/create_books", status_code=status.HTTP_201_CREATED)
async def create_books(book_request: Book_Request):
    new_book = Book(
        id=0,  # temporary
        title=book_request.title,
        author=book_request.author,
        description=book_request.description,
        rating=book_request.rating,
    )

    new_book = find_book_id(new_book)
    BOOKS.append(new_book)

    return new_book


@app.put("/books/update_books", status_code=status.HTTP_204_NO_CONTENT)
async def update_books(book: Book_Request):
    book_changed = False

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = Book(
                id=book.id,
                title=book.title,
                author=book.author,
                description=book.description,
                rating=book.rating,
            )
            book_changed = True

    if not book_changed:
        raise HTTPException(status_code=404, detail="Item not found")


def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT )
async def delete_books(book_id: int = Path(gt=0)):
    book_changed = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            deleted_book = BOOKS.pop(i)
            book_changed = True
            return deleted_book

    if not book_changed:
        raise HTTPException(status_code=404, detail="book not found")
