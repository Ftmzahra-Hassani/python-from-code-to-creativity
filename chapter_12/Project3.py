import sqlite3

connection = sqlite3.connect("library.db")

try:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER
        )
    """)

    connection.commit()

finally:
    connection.close()
import sqlite3

def add_book(title, author, year):
    connection = sqlite3.connect("library.db")

    try:
        connection.execute(
            """
            INSERT INTO books (title, author, year)
            VALUES (?, ?, ?)
            """,
            (title, author, year)
        )

        connection.commit()

    finally:
        connection.close()


add_book("Python Basics", "A. Writer", 2025)
import sqlite3

def show_books():
    connection = sqlite3.connect("library.db")

    try:
        cursor = connection.execute(
            "SELECT id, title, author, year FROM books ORDER BY title"
        )

        rows = cursor.fetchall()

        for row in rows:
            print(row)

    finally:
        connection.close()


show_books()
def update_book(book_id, new_title):
    connection = sqlite3.connect("library.db")

    try:
        connection.execute(
            "UPDATE books SET title = ? WHERE id = ?",
            (new_title, book_id)
        )
        connection.commit()

    finally:
        connection.close()


def delete_book(book_id):
    connection = sqlite3.connect("library.db")

    try:
        connection.execute(
            "DELETE FROM books WHERE id = ?",
            (book_id,)
        )
        connection.commit()

    finally:
        connection.close()
