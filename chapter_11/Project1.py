import sqlite3


DATABASE_NAME = "school.db"


def create_database():
    with sqlite3.connect(DATABASE_NAME) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER NOT NULL CHECK (age >= 0))""")


def add_student(name, age):
    with sqlite3.connect(DATABASE_NAME) as connection:
        connection.execute(
            "INSERT INTO students (name, age) VALUES (?, ?)",
            (name, age))

    print("Student added successfully.")


def show_students():
    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.execute("SELECT id, name, age FROM students ORDER BY id")

        students = cursor.fetchall()

    if not students:
        print("No students found.")
        return

    for student in students:
        print(student)


def find_student(student_id):
    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.execute(
            "SELECT id, name, age FROM students WHERE id = ?",
            (student_id,))

        student = cursor.fetchone()

    if student is None:
        print("Student not found.")
    else:
        print(student)


def update_student_age(student_id, new_age):
    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.execute(
            "UPDATE students SET age = ? WHERE id = ?",
            (new_age, student_id))

    if cursor.rowcount == 0:
        print("Student not found.")
    else:
        print("Student updated successfully.")


def delete_student(student_id):
    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.execute(
            "DELETE FROM students WHERE id = ?",(student_id,))

    if cursor.rowcount == 0:
        print("Student not found.")
    else:
        print("Student deleted successfully.")


def main():
    create_database()

    while True:
        print("\nStudent Management System")
        print("1. Add student")
        print("2. Show students")
        print("3. Find student")
        print("4. Update student age")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                name = input("Enter student name: ")
                age = int(input("Enter student age: "))

                if not name.strip():
                    print("Name cannot be empty.")
                    continue

                if age < 0:
                    print("Age cannot be negative.")
                    continue

                add_student(name, age)

            elif choice == "2":
                show_students()

            elif choice == "3":
                student_id = int(input("Enter student ID: "))
                find_student(student_id)

            elif choice == "4":
                student_id = int(input("Enter student ID: "))
                new_age = int(input("Enter new age: "))

                if new_age < 0:
                    print("Age cannot be negative.")
                    continue

                update_student_age(student_id, new_age)

            elif choice == "5":
                student_id = int(input("Enter student ID: "))
                delete_student(student_id)

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except ValueError:
            print("Please enter a valid number.")

        except sqlite3.Error as error:
            print("Database error:", error)


if __name__ == "__main__":
    main()
