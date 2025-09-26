from fastapi import FastAPI
from database import init_db
from crud import add_book, get_books, delete_book,edit_book,search_books
from validation import create_validation

app = FastAPI()

init_db()

@app.post("/books")
def create_book(title:str, author:str, year:int, catagory:str, rating:float, price:float):
    errors = create_validation(title, author, year, catagory, rating, price)
    if errors and "errors" in errors:
        return errors
    return add_book(title, author, year, catagory, rating, price)

@app.get("/books/all")
def all_books():
    return get_books()

@app.delete("/books/{id}")
def remove_book(id:int):
    return delete_book(id)

@app.put("/books/{id}")
def modify_book(id, title:str = None, rating:float = None, price:str = None):
    return edit_book(id, title, rating, price)

@app.get("/books")
def search_book(title=None, author=None, category=None, min_price=None, max_price=None, sort_by=None, order="asc"):
    return search_books(title,author,category,min_price, max_price, sort_by, order)