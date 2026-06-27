class Library:
    def __init__(self):
        self.books = {}

    def add_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        self.books[book_id] = {
            "Title": title,
            "Author": author,
            "Status": "Available"
        }

        print("Book Added Successfully!")

    def view_books(self):
        if not self.books:
            print("\nNo books available.")
            return

        print("\n------ Book List ------")

        for book_id, details in self.books.items():
            print(f"""
Book ID : {book_id}
Title   : {details['Title']}
Author  : {details['Author']}
Status  : {details['Status']}
----------------------------""")

    def search_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            details = self.books[book_id]

            print("\nBook Found")
            print("Book ID :", book_id)
            print("Title   :", details["Title"])
            print("Author  :", details["Author"])
            print("Status  :", details["Status"])
        else:
            print("Book Not Found.")

    def issue_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:

            if self.books[book_id]["Status"] == "Available":
                self.books[book_id]["Status"] = "Issued"
                print("Book Issued Successfully.")
            else:
                print("Book Already Issued.")

        else:
            print("Book Not Found.")

    def return_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:

            if self.books[book_id]["Status"] == "Issued":
                self.books[book_id]["Status"] = "Available"
                print("Book Returned Successfully.")
            else:
                print("Book was not issued.")

        else:
            print("Book Not Found.")

    def delete_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            del self.books[book_id]
            print("Book Deleted Successfully.")
        else:
            print("Book Not Found.")


library = Library()

while True:

    print("""
========== Library Management System ==========
1. Add Book
2. View Books
3. Search Book
4. Issue Book
5. Return Book
6. Delete Book
7. Exit
==============================================
""")

    choice = input("Enter Your Choice: ")   

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.delete_book()

    elif choice == "7":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid Choice!")
