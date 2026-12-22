from database import get_connection


def add_book(title, author, year):
    connection = get_connection()

    try:
        with connection:
            connection.execute(
                """
                INSERT INTO books (title, author, year)
                VALUES (?, ?, ?)
                """,
(title, author, year)
            )
    finally:
        connection.close()


def get_all_books():
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT id, title, author, year
            FROM books
            ORDER BY title
            """
        )
        return cursor.fetchall()

    finally:
        connection.close()


def search_books(keyword):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT id, title, author, year
            FROM books
            WHERE title LIKE ?
            ORDER BY title
            """,
            (f"%{keyword}%",)
        )
        return cursor.fetchall()

    finally:
        connection.close()


def update_book(book_id, title, author, year):
    connection = get_connection()

    try:
        with connection:
            cursor = connection.execute(
                """
                UPDATE books
                SET title = ?, author = ?, year = ?
                WHERE id = ?
                """,
                (title, author, year, book_id))
        return cursor.rowcount > 0
    finally:
        connection.close()


def delete_book(book_id):
    connection = get_connection()

    try:
        with connection:
            cursor = connection.execute("DELETE FROM books WHERE id = ?",(book_id,))
	    
        return cursor.rowcount > 0
    finally:
        connection.close()
