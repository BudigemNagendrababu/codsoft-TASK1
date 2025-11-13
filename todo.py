import json
import os

# File to store tasks
TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks found.")
        return
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, start=1):
        status = "✅" if task["completed"] else "❌"
        print(f"{i}. {task['title']} — {status}")


def add_task(tasks):
    """Add a new task."""
    title = input("\nEnter task title: ")
    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")


def update_task(tasks):
    """Mark a task as completed or edit title."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("\nEnter task number to update: ")) - 1
        if 0 <= index < len(tasks):
            print("1. Mark as completed")
            print("2. Edit title")
            choice = input("Choose an option: ")

            if choice == "1":
                tasks[index]["completed"] = True
                print("Task marked as completed.")
            elif choice == "2":
                new_title = input("Enter new title: ")
                tasks[index]["title"] = new_title
                print("Task updated.")
            else:
                print("Invalid choice.")

            save_tasks(tasks)
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    """Delete a task."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("\nEnter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            tasks.pop(index)
            save_tasks(tasks)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST MENU ======")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting... Have a productive day!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
