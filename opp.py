class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def categorize_book(self):
        if self.price >= 1000:
            return "Premium"
        elif self.price >= 500:
            return "Standard"
        else:
            return "Basic"

    def display(self):
        print("Book Title:", self.title)
        print("Author Name:", self.author)
        print("Price: ₹", self.price)
        print("Category:", self.categorize_book())
        print("------------------------")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        for book in self.books:
            book.display()


# Main Program
library = Library()

b1 = Book("Python Programming", "John", 1200)
b2 = Book("DBMS", "Korth", 800)
b3 = Book("C Programming", "Dennis", 400)

library.add_book(b1)
library.add_book(b2)
library.add_book(b3)

print("\nLibrary Book Details:")
library.display_books()