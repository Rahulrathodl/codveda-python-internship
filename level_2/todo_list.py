import json

FILE_NAME = "tasks.json"


def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: tasks.json contains invalid data.")
        return []


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task():
    task = input("Enter a task: ").strip()

    if task:
        tasks.append({
            "task": task,
            "completed": False
        })
        save_tasks()
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


def view_tasks():
    if not tasks:
        print("No tasks found.")
        return

    print("\n=== Your Tasks ===")

    for i, item in enumerate(tasks, start=1):
        status = "Completed" if item["completed"] else "Pending"
        print(f"{i}. {item['task']} - {status}")


def delete_task():
    if not tasks:
        print("No tasks to delete.")
        return

    try:
        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            save_tasks()
            print(f"Deleted: {deleted_task['task']}")
        else:
            print("Error: Task does not exist.")

    except ValueError:
        print("Error: Please enter a valid number.")


def mark_completed():
    if not tasks:
        print("No tasks available.")
        return

    try:
        task_number = int(input("Enter task number to mark as completed: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Error: Task does not exist.")

    except ValueError:
        print("Error: Please enter a valid number.")


def main():
    global tasks

    tasks = load_tasks()

    while True:
        print("\n=== To-Do List ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            delete_task()

        elif choice == "4":
            mark_completed()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()