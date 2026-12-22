from database import initialize_database
from operations import (
    add_book,
    get_all_books,
    search_books,
    update_book,
    delete_book
)


def display_books(books):
    if not books:
        print("No books found.")
        return

    for book in books:
        book_id, title, author, year = book

        print(
            f"ID: {book_id} | "
            f"Title: {title} | "
            f"Author: {author} | "
            f"Year: {year}"
        )


def main():
    initialize_database()

    while True:
        print("\n--- Library Management System ---")
        print("1. Add book")
        print("2. Show all books")
        print("3. Search books")
        print("4. Update book")
        print("5. Delete book")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                year_text = input("Publication year: ").strip()

                if not title or not author:
                    print("Title and author are required.")
                    continue

                year = int(year_text) if year_text else None

                add_book(title, author, year)
                print("Book added successfully.")

            elif choice == "2":
                display_books(get_all_books())

            elif choice == "3":
                keyword = input("Enter title keyword: ").strip()
                display_books(search_books(keyword))

            elif choice == "4":
                book_id = int(input("Book ID: "))
                title = input("New title: ").strip()
                author = input("New author: ").strip()
                year_text = input("New year: ").strip()

                if not title or not author:
                    print("Title and author are required.")
                    continue

                year = int(year_text) if year_text else None

                result = update_book(
                    book_id, title, author, year
                )

                if result:
                    print("Book updated successfully.")
                else:
                    print("Book not found.")

            elif choice == "5":
                book_id = int(input("Book ID: "))

                result = delete_book(book_id)

                if result:
                    print("Book deleted successfully.")
                else:
                    print("Book not found.")

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except ValueError:
            print("Please enter valid numeric values.")

        except Exception as error:
            print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()