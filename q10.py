# Design a Python class to represent a book in a library system, storing details such as
# title, author, ISBN number, availability status, and the number of copies. Include
# methods to issue a book (decrease copies), return a book (increase copies), and check
# if a book is available. Finally, create multiple book objects and simulate issuing and
# returning books to demonstrate how the system works.

class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    # Issue book
    def issue_book(self, amount=1):
        if self.copies >= amount:
            self.copies -= amount
            print(f"{amount} copy/copies issued.")
        else:
            print("Not enough copies available.")

    # Return book
    def return_book(self, amount=1):
        self.copies += amount
        print(f"{amount} copy/copies returned.")

    # Check availability
    def is_available(self):
        if self.copies > 0:
            print(f"Book '{self.title}' is available ({self.copies} copies).")
            return True
        else:
            print(f"Book '{self.title}' is not available.")
            return False


# Create book objects
b1 = Book("Python Basics", "ABC", 101, 3)
b2 = Book("Data Science", "XYZ", 102, 1)

# Simulate issuing and returning
b1.is_available()
b1.issue_book(2)
b1.is_available()
b1.issue_book(2)   # not enough copies
b1.return_book(1)
b1.is_available()

print()

b2.is_available()
b2.issue_book()
b2.is_available()
