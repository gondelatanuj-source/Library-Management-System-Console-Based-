class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        book = Book(book_id, title, author)
        self.books.append(book)
        print("✅ Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available in library!")
        else:
            print("\n--- Book List ---")
            for book in self.books:
                book.display()

    def search_book(self):
        search_id = input("Enter Book ID to search: ")
        for book in self.books:
            if book.book_id == search_id:
                print("\n--- Book Found ---")
                book.display()
                return
        print("❌ Book not found!")


def main():
    library = Library()
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book by ID")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            library.search_book()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()