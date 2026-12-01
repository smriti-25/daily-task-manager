
import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def show_menu():
    print("\n================================")
    print("       DAILY TASK MANAGER")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Task Statistics")
    print("6. Exit")


def show_statistics(tasks):
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    pending_tasks = total_tasks - completed_tasks

    if total_tasks > 0:
        percentage = (completed_tasks / total_tasks) * 100
    else:
        percentage = 0

    print("\n========== TASK STATISTICS ==========")
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed Tasks: {completed_tasks}")
    print(f"Pending Tasks: {pending_tasks}")
    print(f"Completion Percentage: {percentage:.2f}%")
    print("=====================================")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("\nEnter your choice: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append({"name": task, "completed": False})
            save_tasks(tasks)
            print("Task added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{i}. {task['name']} - {status}")

        elif choice == "3":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task['name']}")

                try:
                    task_number = int(input("Enter task number to complete: "))

                    if 1 <= task_number <= len(tasks):
                        tasks[task_number - 1]["completed"] = True
                        save_tasks(tasks)
                        print("Task marked as completed!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task['name']}")

                try:
                    task_number = int(input("Enter task number to delete: "))

                    if 1 <= task_number <= len(tasks):
                        deleted_task = tasks.pop(task_number - 1)
                        save_tasks(tasks)
                        print(f"Task '{deleted_task['name']}' deleted successfully!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "5":
            show_statistics(tasks)

        elif choice == "6":
            print("Thank you for using Daily Task Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
