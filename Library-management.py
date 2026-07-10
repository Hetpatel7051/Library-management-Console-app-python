# from venv import create

# from streamlit import json, title
# import json

# # create a database for library management system using json file 
# class Library:
#     def __init__(self, books=None):
#         self.books = books if books is not None else []

#     # with open("book.json", "a") as file:
#     #             file.write(f"{title},{author},{ID},{quantity}\n")
#     #             json.dump(self.books, open("book.json", "w"), indent=4)

#     def add_book(self):
#         title = input("Enter title of Book: ")
#         if title == "":
#             print("Book title cannot be empty.")
#             return 

#         author = input("Enter author of Book: ")
#         ID = int(input("Enter Book's id : "))
#         if any(book["id"] == ID for book in self.books):
#             print("Book with this ID already exists.")
#             return
#         elif not isinstance(ID, int):
#             print("Invalid ID. Please enter a number.")
#             return
#         try:
#             quantity = int(input("Enter Quantity of Book: "))
#             if quantity < 0:
#                 print("Quantity cannot be negative.")
#                 return
#         except ValueError:
#             print("Invalid quantity. Please enter a number.")
#             return
#         print("Book added successfully")

#     def add_member():
#         name + input("")
       

#     def display_book(self):
#         if not self.books:
#             print("No books available.")
#             return self.books
#         for book in self.books:
#             print("\n Book Title:", book["title"])
#             print("Book Author:", book["author"])
#             print("Book ID:", book["id"])
#             print("Book Quantity:", book["quantity"])
#         return self.books

#     def issue_book(self):
#         book_id = input("Enter Book ID to issue: ")
#         for book in self.books:
#             if book["id"] == book_id:
#                 if book["quantity"] > 0:
#                     book["quantity"] -= 1
#                     print("Book issued successfully.")
#                 else:
#                     print("No copies available to issue.")
#                 break
#         else:
#             print("Book not found in any library.")
#         return self.books

#     def return_book(self):
#         book_id = input("Enter Book ID to return: ")
#         for book in self.books:
#             if book["id"] == book_id:
#                 book["quantity"] += 1
#                 print("Book returned successfully.")
#                 return self.books
#         else:
#             print("Book not found in any library.")
#         return self.books



#     def remove_book(self):

#         title = input("Enter Book Name : ")

#         for book in self.books:

#             if book["title"] == title:

#                 self.books.remove(book)

#                 self.save_data()

#                 print("Book Removed")

#                 return

#         print("Book Not Found")


# data_to_store = {
#         "Book_name": Library.books,
#         "Book.Author": Library.books,
#         "Book.ID": Library.books,
#         "Book.Quantity": Library.books
#     }

# with open("Library.json", "a", encoding="utf-8") as json_file:
#        json.dump(data_to_store, json_file, indent=4)



# def main():

#     books = []
#     library = Library(books)
    
#     while True:
#         print("\n1. Add book")
#         print("2. Display books")
#         print("3. Issue book")
#         print("4. Return book")
#         print("5. Remove book")
#         print("6. Add member")
#         print("7. Quit")

#         try:
#             choice = int(input("Enter your choice: "))
            
#             if choice == 1:
#                 library.add_book()
#             elif choice == 2:
#                 library.display_book()
#             elif choice == 3:
#                 library.issue_book()
#             elif choice == 4:
#                 library.return_book()
#             elif choice == 5:
#                 library.remove_book()
#             elif choice == 6:
#                 print("Thank you for using the library system. Goodbye!")
#                 break
#             else:
#                 print("Invalid choice! Please try again.")
#         except ValueError:
#             print("Invalid input. Please enter a number.")


# if __name__ == "__main__":
#     main()


from venv import create

from streamlit import json, title
import json

# create a database for library management system using json file 
class Library:
    def __init__(self, books=None):
        self.books = books if books is not None else []

    # with open("book.json", "a") as file:
    #             file.write(f"{title},{author},{ID},{quantity}\n")
    #             json.dump(self.books, open("book.json", "w"), indent=4)

    def add_book(self):
        title = input("Enter title of Book: ")
        if title == "":
            print("Book title cannot be empty.")
            return 

        author = input("Enter author of Book: ")
        ID = int(input("Enter Book's id : "))
        if any(book["id"] == ID for book in self.books):
            print("Book with this ID already exists.")
            return
        elif not isinstance(ID, int):
            print("Invalid ID. Please enter a number.")
            return
        try:
            quantity = int(input("Enter Quantity of Book: "))
            if quantity < 0:
                print("Quantity cannot be negative.")
                return
        except ValueError:
            print("Invalid quantity. Please enter a number.")
            return
        print("Book added successfully")
       

    def display_book(self):
        if not self.books:
            print("No books available.")
            return self.books
        for book in self.books:
            print("\n Book Title:", book["title"])
            print("Book Author:", book["author"])
            print("Book ID:", book["id"])
            print("Book Quantity:", book["quantity"])
        return self.books

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")
        for book in self.books:
            if book["id"] == book_id:
                if book["quantity"] > 0:
                    book["quantity"] -= 1
                    print("Book issued successfully.")
                else:
                    print("No copies available to issue.")
                break
        else:
            print("Book not found in any library.")
        return self.books

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        for book in self.books:
            if book["id"] == book_id:
                book["quantity"] += 1
                print("Book returned successfully.")
                return self.books
        else:
            print("Book not found in any library.")
        return self.books



    def remove_book(self):

        title = input("Enter Book Name : ")

        for book in self.books:

            if book["title"] == title:

                self.books.remove(book)

                self.save_data()

                print("Book Removed")

                return

        print("Book Not Found")


data_to_store = {
        "Book_name": Library.books,
        "Book.Author": Library.books,
        "Book.ID": Library.books,
        "Book.Quantity": Library.books
    }

with open("Library.json", "a", encoding="utf-8") as json_file:
       json.dump(data_to_store, json_file, indent=4)



def main():

    books = []
    library = Library(books)
    
    while True:
        print("\n1. Add book")
        print("2. Display books")
        print("3. Issue book")
        print("4. Return book")
        print("5. Remove book")
        print("6. Quit")
        
        try:
            choice = int(input("Enter your choice: "))
            
            if choice == 1:
                library.add_book()
            elif choice == 2:
                library.display_book()
            elif choice == 3:
                library.issue_book()
            elif choice == 4:
                library.return_book()
            elif choice == 5:
                library.remove_book()
            elif choice == 6:
                print("Thank you for using the library system. Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()



    