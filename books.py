from utils import sb

def add_book(title, author, category, stock):
    resp = sb.table("books").insert({
        "title": title,
        "author": author,
        "category": category,
        "stock": stock
    }).execute()
    return resp.data

def list_books():
    resp = sb.table("books").select("*").execute()
    return resp.data

def update_stock(book_id, new_stock):
    resp = sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute()
    return resp.data

def delete_book(book_id):
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute()
    if borrowed.data:
        return {"error": "Book is currently borrowed, cannot delete."}
    resp = sb.table("books").delete().eq("book_id", book_id).execute()
    return resp.data
