
# Library Management System

A simple Python library management system built using
Object-Oriented Programming (OOP).

## Features

- Add books and register members.
- Borrow and return books.
- Enforce a borrowing limit of three books per member.
- Track available book copies.
- Search books by title, author, or ISBN.
- Calculate borrowing due dates (14 days).
- Generate reports of overdue books.
- Handle invalid requests with clear error messages.

## Project Structure

```text
library-management-system/
├── main.py
├── README.md
└── .gitignore
```

## Class Responsibilities

### 1. Book

Represents an individual book.

It stores the title, author, ISBN, total copies, and
available copies.

It also handles availability checks and copy updates.

### 2. Member

Represents a registered library member.

It stores member information and a list of borrowed
loans.

It enforces the borrowing limit of three books.

### 3. Library

Manages the entire library system.

It handles book registration, member registration,
borrowing, returning, searching, and overdue reports.

### 4. Loan

Stores information about an individual borrowing
transaction, including the ISBN, book title,
borrowing date, and due date.

## Why Separate Classes?

Each class has a specific responsibility.

Keeping book information, member borrowing rules,
and library operations separate makes the program
easier to understand, maintain, test, and extend.

Putting everything into one class would mix unrelated
responsibilities and make future changes more difficult.

## Date Management

The system uses Python's `datetime` module.

Each loan receives a due date 14 days after borrowing.
The overdue report compares actual date objects rather
than strings.

## How to Run

Requirements: Python 3.7+

Run the program:

```bash
python main.py
```

No external packages are required.

## Sample Data

The demonstration includes five books and three
members with different borrowing scenarios.

All sample data is fictional.
