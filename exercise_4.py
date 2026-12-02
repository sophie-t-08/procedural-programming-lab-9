class Book:
    def __init__(self, title, author, is_available):
        self.title = title
        self.author = author
        self.is_available = is_available

class Library:
    def __init__(self, books):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.is_available == True:
                    self.books.remove(book)
                    print(f"{book.title} has been borrowed.")
                else:
                    print(f"{book.title} isn't available.")
                break
        book.is_available = False
    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.append(book)
                print(f"{book.title} has been returned.")
                book.is_available = True
                break
    def display_book(self):
        for book in self.books:
            print(f"Books: {book.title}, {book.author}, {book.is_available}")

book1 = Book("1984", "George Orwell", True)
book2 = Book("Python 101", "Guido van Rossum", True)
book3 = Book("Data Science Handbook", "Jake VanderPlas", True)

lib = Library(books=[])

lib.add_book(book1)
lib.add_book(book2)
lib.add_book(book3)

lib.display_book()

lib.borrow_book("1984")

lib.borrow_book("1984")

lib.return_book("1984")

lib.display_book()