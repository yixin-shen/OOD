from datetime import date, timedelta

class Book:
    def __init__(self, book_id, title, count):
        self.book_id = book_id
        self.title = title
        self.count = count
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = {}

        self.loans_days = 24
        self.fine_per_day = 2

    def add_book(self, book_id, title, count):
        self.books[book_id] = Book(book_id, title, count)

    def add_member(self, member_id, name):
        self.members[member_id] = Member(name, member_id)
    
    def borrow(self, member_id, book_id, today):
        book = self.books[book_id]
        
        if book.count == 0:
            print("cannot rent")
            return False
        key = (member_id, book_id)
        
        if key in self.loans:
            print("repeat rent")
            return False
        book.count -= 1
        due_date = today + timedelta(days = self.loans_days)
        self.loans[key] = due_date
        print("member", member_id, "borrow book", book_id, "duedate", due_date)
        return True
        
    def return_book(self, member_id, book_id, today):
        key = (member_id, book_id)
        if key not in self.loans:
            print("nonexist return")
            return False

        due_date = self.loans[key]
        fine = max(0, (today - due_date).days) * self.fine_per_day 

        self.books[book_id].count += 1
        del self.loans[key]

        return fine
lib = Library()

lib.add_book(1, "Harry Potter", 2)
lib.add_member(101, "Alice")

lib.borrow(101, 1, date(2026, 6, 1))

fine = lib.return_book(101, 1, date(2026, 6, 20))
print(fine)
