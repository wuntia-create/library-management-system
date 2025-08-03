class Library:
    def __init__(self, book_list):
        self.books = book_list
        self.lended_books = {}
        print("Library Initialized")
    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            if book not in self.lended_books:
                print(f" - {book}")
    def lend_book(self, book_name, user):
        if book_name in self.books:
            if book_name not in self.lended_books:
                self.lended_books[book_name] = user
                print(f"'{book_name}' has been lende to {user}.")
            else:
                print(f"Book already lended to {self.lended_books[book_name]}.")
        else:
            print("Book not found in the library.")
    def return_book(self, book_name):
        if book_name in self.lended_books:
            del self.lended_books[book_name]
            print(f"'{book_name}' has been returned.")
        else:
            print("This book was not lended or doesn't exist.")
    def add_book(self, book_name):
        if book_name not in self.books:
            self.books.append(book_name)
            print(f"'{book_name}' added to library.")
        else:
            print("Book already exists in the library.")
    def __del__(self):
        print("Library system closed.")
library  = Library(["Stolen heir","Queen of nothing","Wicked King","Cruel Prince"])
while True:
    print("\n~~~~~~Library Menu ~~~~~~")
    print("1. Display Books")
    print("2. Lend Book")
    print("3. Return Book")
    print("4. Add Book")
    print("5. Exit")
    choice = input("Enter your choice (1-5):")
    if choice == "1":
        library.display_books()
    elif choice == "2":
        book = input("Enter book name to lend:")
        user = input("Enter your name:")
        library.lend_book(book, user)
    elif choice == "3":
        book = input("Enter book name to return:")
        library.return_book(book)
    elif choice == "4":
        book = input(" Enter a new book to add:")
        library.add_book(book)
    elif choice == "5":
        del library
        break
    else:
        print("Invalid choice")