
from dataclasses import dataclass
from datetime import date, timedelta

# -------------------- Loan --------------------

@dataclass
class Loan:
    isbn: str
    title: str
    borrowed_on: date
    due_date: date


# -------------------- Book --------------------

class Book:
    def __init__(self, title, author, isbn, copies_total):
        if copies_total < 0:
            raise ValueError("Total copies cannot be negative.")

        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies_total = copies_total
        self.copies_available = copies_total

    def is_available(self):
        return self.copies_available > 0

    def borrow_copy(self):
        if not self.is_available():
            return False

        self.copies_available -= 1
        return True

    def return_copy(self):
        if self.copies_available < self.copies_total:
            self.copies_available += 1
            return True

        return False

    def __str__(self):
        return (
            f"Title: {self.title} | "
            f"Author: {self.author} | "
            f"ISBN: {self.isbn} | "
            f"Available: {self.copies_available}/{self.copies_total}"
        )


# -------------------- Member --------------------

class Member:
    BORROWING_LIMIT = 3

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def can_borrow(self):
        return len(self.borrowed_books) < self.BORROWING_LIMIT

    def borrow_book(self, loan):
        if not self.can_borrow():
            print(
                f"Error: {self.name} has reached "
                f"the borrowing limit of 3 books."
            )
            return False

        if any(
            borrowed.isbn == loan.isbn
            for borrowed in self.borrowed_books
        ):
            print(f"Error: {self.name} already borrowed this book.")
            return False

        self.borrowed_books.append(loan)
        return True

    def return_book(self, isbn):
        for loan in self.borrowed_books:
            if loan.isbn == isbn:
                self.borrowed_books.remove(loan)
                return loan

        return None

    def __str__(self):
        return (
            f"Member: {self.name} | "
            f"ID: {self.member_id} | "
            f"Borrowed: {len(self.borrowed_books)}/"
            f"{self.BORROWING_LIMIT}"
        )


# -------------------- Library --------------------

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        if book.isbn in self.books:
            print(f"Error: ISBN {book.isbn} already exists.")
            return False

        self.books[book.isbn] = book
        print(f"Added: {book.title}")
        return True

    def register_member(self, member):
        if member.member_id in self.members:
            print(f"Error: Member ID {member.member_id} already exists.")
            return False

        self.members[member.member_id] = member
        print(f"Registered: {member.name}")
        return True

    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)

        if member is None:
            print(f"Error: Member ID {member_id} was not found.")
            return False

        book = self.books.get(isbn)

        if book is None:
            print(f"Error: ISBN {isbn} was not found.")
            return False

        if not book.is_available():
            print(f"Error: '{book.title}' has no available copies.")
            return False

        today = date.today()
        due_date = today + timedelta(days=14)

        loan = Loan(
            isbn=isbn,
            title=book.title,
            borrowed_on=today,
            due_date=due_date
        )

        # The Member class enforces its own borrowing rules.
        if not member.borrow_book(loan):
            return False

        book.borrow_copy()

        print(f"Success: {member.name} borrowed '{book.title}'.")
        print(f"Due date: {due_date}")

        return True

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)

        if member is None:
            print(f"Error: Member ID {member_id} was not found.")
            return False

        book = self.books.get(isbn)

        if book is None:
            print(f"Error: ISBN {isbn} was not found.")
            return False

        loan = member.return_book(isbn)

        if loan is None:
            print(
                f"Error: {member.name} did not borrow "
                f"'{book.title}'."
            )
            return False

        book.return_copy()

        print(f"Success: {member.name} returned '{book.title}'.")
        return True

    def search_books(self, keyword):
        keyword = keyword.lower()

        results = [
            book for book in self.books.values()
            if keyword in book.title.lower()
            or keyword in book.author.lower()
            or keyword in book.isbn.lower()
        ]

        if not results:
            print(f"No books found matching '{keyword}'.")
            return []

        print(f"\nSearch results for '{keyword}':")

        for book in results:
            print(book)

        return results

    def overdue_report(self, today):
        print("\n========== OVERDUE REPORT ==========")

        overdue_loans = []

        for member in self.members.values():
            for loan in member.borrowed_books:
                if loan.due_date < today:
                    overdue_loans.append((member, loan))

        if not overdue_loans:
            print("No overdue books.")
            return []

        for member, loan in overdue_loans:
            days_overdue = (today - loan.due_date).days

            print(
                f"Member: {member.name} | "
                f"Book: {loan.title} | "
                f"Due: {loan.due_date} | "
                f"Days overdue: {days_overdue}"
            )

        return overdue_loans


# -------------------- Main Demo --------------------

def main():
    library = Library()

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========\n")

    # 1. Add five books
    print("ADDING BOOKS")

    books = [
        Book("Python Crash Course", "Eric Matthes", "ISBN001", 2),
        Book("Clean Code", "Robert C. Martin", "ISBN002", 1),
        Book("Atomic Habits", "James Clear", "ISBN003", 2),
        Book("The Pragmatic Programmer", "David Thomas", "ISBN004", 1),
        Book("Deep Work", "Cal Newport", "ISBN005", 2),
    ]

    for book in books:
        library.add_book(book)

    # 2. Register three members
    print("\nREGISTERING MEMBERS")

    members = [
        Member("Alex", "M001"),
        Member("Emma", "M002"),
        Member("Daniel", "M003"),
    ]

    for member in members:
        library.register_member(member)

    # 3. Successful borrowing
    print("\nTEST 1: SUCCESSFUL BORROWING")

    library.borrow_book("M001", "ISBN001")

    # 4. Unavailable book
    print("\nTEST 2: BORROWING AN UNAVAILABLE BOOK")

    library.borrow_book("M001", "ISBN002")
    library.borrow_book("M002", "ISBN002")

    # 5. Borrowing limit
    print("\nTEST 3: BORROWING LIMIT")

    library.borrow_book("M001", "ISBN003")
    library.borrow_book("M001", "ISBN004")
    library.borrow_book("M001", "ISBN005")

    # This fourth book must be rejected.
    library.borrow_book("M001", "ISBN003")

    # 6. Return a book
    print("\nTEST 4: RETURNING A BOOK")

    library.return_book("M001", "ISBN001")

    # 7. Invalid return
    print("\nTEST 5: INVALID RETURN")

    library.return_book("M003", "ISBN001")

    # 8. Search books
    print("\nTEST 6: SEARCHING BOOKS")

    library.search_books("python")

    # 9. Invalid requests
    print("\nTEST 7: INVALID REQUESTS")

    library.borrow_book("M999", "ISBN001")
    library.borrow_book("M003", "ISBN999")

    # 10. Overdue report
    print("\nTEST 8: OVERDUE REPORT")

    simulated_today = date.today() + timedelta(days=30)

    print(f"Simulated date: {simulated_today}")

    library.overdue_report(simulated_today)

    # 11. Final library status
    print("\n========== FINAL LIBRARY STATUS ==========")

    for book in library.books.values():
        print(book)

    print("\n========== MEMBERS ==========")

    for member in library.members.values():
        print(member)

    print("\n========== DEMO COMPLETED ==========")


if __name__ == "__main__":
    main()
