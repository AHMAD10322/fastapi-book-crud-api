from fastapi import FastAPI, Body

app = FastAPI()


BOOKS = [
    {"title": "Book1", "author": "Author1", "category": "Fiction"},
    {"title": "Book2", "author": "Author2", "category": "Science"},
    {"title": "Book3", "author": "Author3", "category": "Math"},
    {"title": "Book4", "author": "Author4", "category": "History"},
    {"title": "Book5", "author": "Author5", "category": "Programming"},
    {"title": "Book6 ", "author": "Author6", "category": "English"},
]


@app.get("/books")
async def read_books():
    return BOOKS


# Get book by title
@app.get("/books/title/{book_title}")
async def read_book_by_title(book_title: str):
    for book in BOOKS:
        if book["title"].casefold() == book_title.casefold():
            return book
    return {"message": "Book not found"}


# Get books by category (Query parameter)
@app.get("/books/category/")
async def read_books_by_category(category: str):
    books_to_return = [
        book for book in BOOKS if book["category"].casefold() == category.casefold()
    ]
    return books_to_return


# Get books by author and category
@app.get("/books/author/{book_author}")
async def read_books_by_author(book_author: str, category: str):
    books_to_return = [
        book
        for book in BOOKS
        if book["author"].casefold() == book_author.casefold()
        and book["category"].casefold() == category.casefold()
    ]
    return books_to_return


@app.post("/books/create_books")
async def create_books(new_book=Body()):
    BOOKS.append(new_book)


@app.put("/books/update_books")
async def update_books(updated_books=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == updated_books.get("title").casefold():
            BOOKS[i] = updated_books


@app.delete("/books/delete_books/{book_title}")
async def delete_books(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
