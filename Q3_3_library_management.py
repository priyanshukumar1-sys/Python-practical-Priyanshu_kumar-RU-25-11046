# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 3 | Question: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not self.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(value):
        digits = value.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    loan_days = 14
    fine_per_day = 2

    def __init__(self):
        self.catalog = {}
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def search(self, text):
        return [b for b in self.catalog.values()
                if text.lower() in b.title.lower() or text.lower() in b.author.lower()]

    def issue(self, isbn, member):
        book = self.catalog.get(isbn)
        if not book: raise ValueError("Book not found.")
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit reached.")
        book.available = False
        member.borrowed[isbn] = date.today()
        self.log.append(f"Issued {book.title} to {member.name}")

    def return_book(self, isbn, member, days_kept):
        if isbn not in member.borrowed: raise ValueError("This member did not borrow the book.")
        late_days = max(0, days_kept - self.loan_days)
        fine = late_days * self.fine_per_day
        member.fine_balance += fine
        member.borrowed.pop(isbn)
        self.catalog[isbn].available = True
        self.log.append(f"Returned {self.catalog[isbn].title}; fine Rs.{fine}")
        return fine

library = Library()
member = Member("M01", "Priyanshu")
for data in [("1234567890", "Python Basics", "A. Author"),
             ("9781234567890", "Learning OOP", "B. Writer"),
             ("9781111111111", "Data Science", "C. Teacher")]:
    library.add_book(Book(*data))

while True:
    print("\n1 Search  2 List books  3 Issue  4 Return  5 Transaction log  0 Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            for b in library.search(input("Title/author: ")):
                print(b.isbn, b.title, "-", b.author, "|", "Available" if b.available else "Issued")
        elif choice == "2":
            for b in library.catalog.values():
                print(b.isbn, b.title, "|", "Available" if b.available else "Issued")
        elif choice == "3":
            library.issue(input("ISBN: "), member)
            print("Book issued.")
        elif choice == "4":
            isbn = input("ISBN: ")
            days = int(input("Number of days kept: "))
            print("Fine: Rs.", library.return_book(isbn, member, days))
        elif choice == "5":
            print("\n".join(library.log) or "No transactions yet.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
