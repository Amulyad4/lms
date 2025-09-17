from members import add_member,list_members,update_member_email,delete_member
from books import add_book,list_books,update_stock,delete_book
from transactions import borrow_book,return_book,borrowed_count_per_member,overdue_members

def menu():
    print("=== Library Management System ===")
    print("1.add member\n2.list member\n3.update email\n4.delete member\n5.add book\n6.list books\n7.update stock\n8.delete book\n9.borrow book\n10.return book\n11.overdue members\n12.books borrowed count\n13.exit")
    
while True:
    menu()
    choice = input("Enter choice: ").strip()

    if choice == "1":
        name = input("Enter member name: ")
        email = input("Enter member email: ")
        print(add_member(name, email))

    elif choice == "2":
        for m in list_members():
            print(m)

    elif choice == "3":
        member_id = int(input("Enter member ID: "))
        new_email = input("Enter new email: ")
        print(update_member_email(member_id, new_email))

    elif choice == "4":
        member_id = int(input("Enter member ID to delete: "))
        print(delete_member(member_id))

    elif choice == "5":
        title = input("Enter book title: ")
        author = input("Enter author: ")
        category = input("Enter category: ")
        stock = int(input("Enter stock: "))
        print(add_book(title, author, category, stock))

    elif choice == "6":
        for b in list_books():
            print(b)

    elif choice == "7":
        book_id = int(input("Enter book ID: "))
        new_stock = int(input("Enter new stock: "))
        print(update_stock(book_id, new_stock))

    elif choice == "8":
        book_id = int(input("Enter book ID to delete: "))
        print(delete_book(book_id))

    elif choice == "9":
        member_id = int(input("Enter member ID: "))
        book_id = int(input("Enter book ID: "))
        print(borrow_book(member_id, book_id))

    elif choice == "10":
        record_id = int(input("Enter borrow record ID: "))
        print(return_book(record_id))

    elif choice == "11":
        print(overdue_members())

    elif choice == "12":
        print(borrowed_count_per_member())

    elif choice == "13":
        print("Exiting...")
        break