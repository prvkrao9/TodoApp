from fastapi import FastAPI,HTTPException,Path,Query,status
from pydantic import BaseModel, Field

app = FastAPI()


class Book():
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_year: int

    def __init__(self, id, title, author, description, rating,published_year):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_year = published_year

class BookRequest(BaseModel):
    id:int|None=Field(description="ID should only be passed for an update request and not for a create request",default=None,ge=1)
    title: str = Field(min_length=3,max_length=50)
    author: str = Field(min_length=3,max_length=100)
    description: str|None
    rating: int=Field(ge=1,le=5)
    published_year: int=Field(ge=1,le=2026)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "C++ Primer",
                "author": "Brittany Cole",
                "description": "Complete Tutorial for C++",
                "rating": 3,
                "published_year": 2020
            }
        }
    }

BOOKS=[
    Book(id=1,title= "Computer Science Pro",author= "Daniel Thomson",description= "Basics of computers",rating= 4,published_year=2019),
    Book(id=2,title= "Python Programming",author= "John Smith",description= "Python Fundamentals",rating= 4,published_year=2016),
    Book(id=3,title= "Java for Beginners",author= "Jeffery Adams",description= "Java Basics",rating= 3,published_year=2020),
    Book(id=4,title= "Database Management",author= "Sony Radcliffe",description= "Basics of DBMS",rating= 2,published_year=2019),
    Book(id=5,title= "Machine Learning",author= "Micheal Shoemaker",description= "AI/ML concepts",rating= 5,published_year=2026),
    Book(id=6,title= "Cloud Computing",author= "Shaun Clinton",description= "Learn how cloud works",rating= 5,published_year=2023),
]

# fetch all books
@app.get("/books",status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

# fetch book by id
@app.get("/books/{book_id}",status_code=status.HTTP_200_OK)
async def read_book_by_id(book_id: int=Path(ge=1)):
    for book in BOOKS:
        if book.id==book_id:
            return book
    raise HTTPException(status_code=404, detail= f"Book with ID {book_id} not found")


#  fetch books by rating
@app.get("/books/",status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating:int=Query(ge=1,le=5)):
    books_to_return = []
    for book in BOOKS:
        if book.rating==rating:
            books_to_return.append(book)
    if books_to_return:
        return books_to_return
    raise HTTPException(status_code=404, detail=f"Books with rating {rating} not found")

#  fetch books by published year
@app.get("/books/publised/",status_code=status.HTTP_200_OK)
async def read_books_by_published_year(year:int=Query(ge=1,le=2026)):
    books_to_return = []
    for book in BOOKS:
        if book.published_year==year:
            books_to_return.append(book)
    if books_to_return:
        return books_to_return
    raise HTTPException(status_code=404, detail=f"Books published in the year {year} not found")


# Create a new book with authomatic ID increment based on the last Book item's ID
@app.post("/books/create_book",status_code=status.HTTP_201_CREATED)
async def create_book(book_request:BookRequest):
    new_book = Book(**book_request.model_dump())
    new_book.id= 1 if len(BOOKS)==0 else BOOKS[-1].id+1
    BOOKS.append(new_book)
    return new_book

#  Update a book based on ID
@app.put("/books/update_book",status_code=status.HTTP_200_OK)
async def update_book(book_request:BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id==book_request.id:
            BOOKS[i]= Book(**book_request.model_dump())
            return BOOKS[i]
    raise HTTPException(status_code=404, detail= f"Book with ID {book_request.id} not found")

#  Delete a book based on ID
@app.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int=Path(ge=1)):
    book_deleted = False
    for i, book in enumerate(BOOKS):
        if book.id == book_id:
            BOOKS.pop(i)
            book_deleted = True
            break
    if not book_deleted:
        raise HTTPException(status_code=404, detail=f"Book with ID {book_id} not found")