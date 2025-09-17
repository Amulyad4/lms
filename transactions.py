from utils import sb
from datetime import datetime, timedelta

def borrow_book(member_id, book_id):
    book = sb.table("books").select("stock").eq("book_id", book_id).single().execute()
    if not book.data:
        return {"error": "Book not found"}
    if book.data["stock"] <= 0:
        return {"error": "Book not available"}
    sb.table("books").update({"stock": book.data["stock"] - 1}).eq("book_id", book_id).execute()

    record = sb.table("borrow_records").insert({
        "member_id": member_id,
        "book_id": book_id
    }).execute()

    return {"success": "Book borrowed successfully", "record": record.data}

def return_book(record_id):
    record = sb.table("borrow_records").select("*").eq("record_id", record_id).single().execute()
    if not record.data or record.data["return_date"] is not None:
        return {"error": "Invalid record or book already returned"}
    
    book_id = record.data["book_id"]
    sb.table("borrow_records").update({"return_date": datetime.now().isoformat()}).eq("record_id", record_id).execute()

    book = sb.table("books").select("stock").eq("book_id", book_id).single().execute()
    sb.table("books").update({"stock": book.data["stock"] + 1}).eq("book_id", book_id).execute()

    return {"success": "Book returned successfully"}

def top_borrowed_books():
    resp = sb.rpc("top_borrowed_books").execute()  
    return resp.data

def overdue_members():
    today = datetime.now()
    overdue_date = today - timedelta(days=14)
    resp = sb.table("borrow_records").select("record_id, member_id, book_id, borrow_date").is_("return_date", None).execute()
    overdue = [r for r in resp.data if datetime.fromisoformat(r["borrow_date"][:-1]) < overdue_date]
    return overdue

def borrowed_count_per_member():
    resp = sb.table("borrow_records").select("member_id").execute()
    counts = {}
    for r in resp.data:
        counts[r["member_id"]] = counts.get(r["member_id"], 0) + 1
    return counts
