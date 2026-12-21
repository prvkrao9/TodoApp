from fastapi import FastAPI,Body

app = FastAPI()


BOOKS=[
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

# get books by title
@app.get("/")
async def root():
    return {"message": "Hello Koti!"}

# fetch all books
@app.get("/books")
async def read_all_books():
    return {"books": BOOKS}

# fetch a book using path parameter
@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book

# fetch all books from a category using query parameter
@app.get("/books/")
async def read_books_by_category(category: str):
    books_to_return =[]
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

# fetch all books from an author
@app.get("/books/byauthor/{book_author}")
async def read_books_by_author(book_author: str):
    books_to_return =[]
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold():
            books_to_return.append(book)
    return books_to_return


#fetch all books from an author and category using query and path parameter
@app.get("/books/{book_author}/")
async def read_books_by_author_and_category(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if (book.get('author').casefold() == book_author.casefold() and
                book.get('category').casefold() == category.casefold()):
            books_to_return.append(book)
    return books_to_return



# create a book
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    print(BOOKS)
    return new_book

# update a book
@app.put("/books/update_book")
async def update_book(updated_book= Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get("title").casefold():
            BOOKS[i]=updated_book
            print(BOOKS)
            return BOOKS[i]

# delete a book
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            deleted_book=BOOKS.pop(i)
            return deleted_book