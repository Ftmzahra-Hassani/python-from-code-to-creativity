import json
from pathlib import Path

FILE_PATH = Path("tasks.json")


def load_tasks():
    if not FILE_PATH.exists():
        return []

    try:
        with FILE_PATH.open("r", encoding="utf-8") as file:
            data = json.load(__file__)

        if isinstance(data, list):
            return data

        print("Invalid data format. Starting with an empty list.")
        return []

    except json.JSONDecodeError:
        print("The JSON file is invalid. Starting with an empty list.")
        return []


def save_tasks(tasks):
    with FILE_PATH.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def main():
    tasks = load_tasks()

    while True:
        print("\n--- Persistent Task Manager ---")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()

            if title:
                tasks.append({
                    "title": title,
                    "done": False
                })
                save_tasks(tasks)
                print("Task saved.")
            else:
                print("Title cannot be empty.")

        elif choice == "2":
            if not tasks:
                print("No tasks found.")
            else:
                for index, task in enumerate(tasks, start=1):
                    status = "Done" if task["done"] else "Pending"
                    print(f"{index}. {task['title']} - {status}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
