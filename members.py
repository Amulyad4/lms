from utils import sb

def add_member(name, email):
    resp = sb.table("members").insert({"name": name, "email": email}).execute()
    return resp.data

def list_members():
    resp = sb.table("members").select("*").execute()
    return resp.data

def update_member_email(member_id, new_email):
    resp = sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute()
    return resp.data

def delete_member(member_id):
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute()
    if borrowed.data:
        return {"error": "Member still has borrowed books, cannot delete."}
    resp = sb.table("members").delete().eq("member_id", member_id).execute()
    return resp.data
