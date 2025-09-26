from database import execute_query

def add_book(title, author, year, catagory, rating, price):
    execute_query("INSERT INTO books (title,author,year,catagory,rating,price) VALUES (?,?,?,?,?,?)",(title, author, year, catagory, rating, price))
    return{"message" : "Book added successfully"}

def get_books():
    return execute_query("SELECT * FROM books", fetch=True)

def delete_book(id):
    if not book_id_exist(id):
        return {"message" : "Book id not found"}
    execute_query("DELETE FROM books WHERE id = ?",(id,))
    return {"message" : "Book deleted successfully"}

def edit_book(id, title, rating, price):

    if not book_id_exist(id):
        return {"message" : "Book id not found"}
    
    if not any([title, rating, price]):
        return {"message" : "error all fields are embty, there are no data to update"}


    execute_query("UPDATE books SET title=COALESCE(?, title), rating=COALESCE(?, rating), price=COALESCE(?, price) WHERE id = ?", (title, rating, price, id))
    return {"message" : "Book edited successfully"}

def search_books(title=None, author=None, category=None, min_price=None, max_price=None, sort_by=None, order="asc"):

    query = "SELECT * FROM books WHERE 1=1"
    params = []

    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")
    if author:
        query += " AND author LIKE ?"
        params.append(f"%{author}%")
    if category:
        query += " AND category LIKE ?"
        params.append(f"%{category}%")
    if min_price:
        query += " AND price >= ?"
        params.append(min_price)
    if max_price:
        query += " AND price <= ?"
        params.append(max_price)

    if sort_by in ["price", "rating", "year"]:
        query += f" ORDER BY {sort_by} {order.upper()}"
    
    results = execute_query(query, params, fetch=True)
    if results is None:
        return {"message" : "Not found"}
    return results #[dict(row) for row in results]

# دالة للتحقق من معرف الصف اذا كان موجود داخل قاعدة البيانات ام لا
def book_id_exist(book_id):
    return execute_query("SELECT id FROM books WHERE id = ?", (book_id,), fetch=True)