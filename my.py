import json
import os
from datetime import datetime

def log_action(action_name):
    def decorator(func):
        def wrapper(self, *args, **kwargs):
            result = func(self, *args, **kwargs)

            with open("library_logs.txt", "a", encoding="utf-8") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] ACTION: {action_name}\n")
            return result
        return wrapper
    return decorator


class Library:
    def __init__(self):
        self.filename = os.path.join(os.path.dirname(__file__), "Library.json")
        self.books = []
        self.members = []
        self.load_data()


    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as file:
                try:
                    data = json.load(file)
                    self.books = data.get("books", [])
                    self.members = data.get("members", [])  #json formate batayuuu 
                except json.JSONDecodeError:
                    pass

    def save_data(self):
        data_to_store = {
            "books": self.books,
            "members": self.members
        }
        with open(self.filename, "w", encoding="utf-8") as json_file:
            json.dump(data_to_store, json_file, indent=4)   # json addd thayuu 

  
    def add_book(self):
        try:
            ID = int(input("Enter Book's id : "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return

        if any(book["id"] == ID for book in self.books):
            print("Book with this ID already exists.")
            return

        title = input("Enter title of Book: ").strip()
        if title == "":
            print("Book title cannot be empty.")
            return

        author = input("Enter author of Book: ").strip()

        new_book = {
            "id": ID,
            "title": title,
            "author": author,
            "available": True
        }
        self.books.append(new_book)
        self.save_data()
        print("Book added successfully")

    def display_book(self):
        if not self.books:
            print("No books available.")
            return self.books
        for book in self.books:
            available = book.get("available", True)
            print("\n  Book Title:", book["title"])
            print("  Book Author:", book["author"])
            print("  Book ID:", book["id"])
            print("  Book Status:", "Available" if available else "Issued")

        return self.books

    def remove_book(self):
        try:
            ID = int(input("Enter Book ID to remove: "))
        except ValueError:
            print("Invalid input.")
            return

        for book in self.books:
            if book["id"] == ID:
                self.books.remove(book)
                self.save_data()
                print("Book Removed")
                return
        print("Book Not Found")

    def search_book(self):
        query = input("Enter Book Title or Author to search: ").strip().lower()
        found = False
        for book in self.books:
            if query in book["title"].lower() or query in book["author"].lower():
                print(f"\nFound -> ID: {book['id']} | Title: {book['title']} | Author: {book['author']}")
                found = True
        if not found:
            print("No matching books found.")

    def add_member(self):
        try:
            roll_no = int(input("Enter Member Roll Number: "))
        except ValueError:
            print("Invalid input. Must be a number.")
            return

   
        if any(member["roll_no"] == roll_no for member in self.members):
            print("Member with this Roll Number already exists.")
            return

        name = input("Enter Member Name: ").strip()
        if name == "":
            print("Name cannot be empty.")
            return

        new_member = {
            "roll_no": roll_no,
            "name": name,
            "issued_books": [] 
        }
        self.members.append(new_member)
        self.save_data()
        print("Member added successfully!")

    def display_members(self):
        if not self.members:
            print("No members registered.")
            return
        for m in self.members:
            print(f"\nRoll No: {m['roll_no']} | Name: {m['name']} | Borrowed IDs: {m['issued_books']}")

  
    @log_action("Book Issued")
    def issue_book(self):
        try:
            roll_no = int(input("Enter Member Roll Number: "))
            book_id = int(input("Enter Book ID to issue: "))
        except ValueError:
            print("Invalid numbers entered.")
            return

  
        current_member = None
        for m in self.members:
            if m["roll_no"] == roll_no:
                current_member = m
                break

        if not current_member:
            print("Member not found.")
            return

        for book in self.books:
            if book["id"] == book_id:
                if not book.get("available", True):
                    print("Book is not currently available.")
                    return
                book["available"] = False
                current_member["issued_books"].append(book_id)
                self.save_data()
                print("Book issued successfully.")
                return
        print("Book not found in the library.")

    @log_action("Book Returned")
    def return_book(self):
        try:
            roll_no = int(input("Enter Member Roll Number: "))
            book_id = int(input("Enter Book ID to return: "))
        except ValueError:
            print("Invalid numbers entered.")
            return

  
        current_member = None
        for m in self.members:
            if m["roll_no"] == roll_no:
                current_member = m
                break

        if not current_member:
            print("Member not found.")
            return

        matched_item = None
        for item in current_member["issued_books"]:
            if item == book_id or (isinstance(item, tuple) and item[0] == book_id):
                matched_item = item
                break

        if matched_item is None:
            print("This member does not have this book checked out.")
            return

        for book in self.books:
            if book["id"] == book_id:
                book["available"] = True
                current_member["issued_books"].remove(matched_item)
                self.save_data()
                print("Book returned successfully.")
                return
        print("Book data mismatch error.")

def main():
    library = Library()
    
    while True:
        print("\n LIBRARY MENU ")
        print("1. Add book")
        print("2. Display books")
        print("3. Search book")
        print("4. Remove book")
        print("5. Add member")
        print("6. Display members")
        print("7. Issue book")
        print("8. Return book")
        print("9. Quit")
    
        
        try:
            choice = int(input("Enter your choice: "))
            
            if choice == 1:
                library.add_book()
            elif choice == choice == 2:
                library.display_book()
            elif choice == 3:
                library.search_book()
            elif choice == 4:
                library.remove_book()
            elif choice == 5:
                library.add_member()
            elif choice == 6:
                library.display_members()
            elif choice == 7:
                library.issue_book()
            elif choice == 8:
                library.return_book()
            elif choice == 9:
                print("Thank you for using the library system. Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()