
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

CATEGORIES = ["College", "Personal", "Work", "Projects", "Other"]


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def get_task_progress(task):
    if "progress" in task:
        return task["progress"]
    return 100 if task["completed"] else 0


def get_task_status(task):
    progress = get_task_progress(task)

    if progress == 100 or task["completed"]:
        return "Completed"
    elif progress > 0:
        return "In Progress"
    return "Pending"


def update_task_progress(task, progress):
    task["progress"] = progress
    task["completed"] = (progress == 100)


def get_progress():
    while True:
        try:
            progress = int(input("Enter task progress (0-100): "))

            if 0 <= progress <= 100:
                return progress

            print("Progress must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid whole number.")


def get_category():
    while True:
        print("\nSelect Task Category:")

        for i, category in enumerate(CATEGORIES, start=1):
            print(f"{i}. {category}")

        choice = input("Enter category choice: ")

        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]

        print("Invalid choice. Please select a valid category.")


# NEW FEATURE: Display task description when available.
def display_task_description(task):
    description = task.get("description", "")

    if description:
        print(f"   Description: {description}")


def check_deadline_reminders(tasks):
    today = datetime.now().date()
    overdue_tasks = []
    upcoming_tasks = []

    for i, task in enumerate(tasks, start=1):
        if get_task_status(task) == "Completed":
            continue

        deadline = task.get("deadline", "")

        if not deadline:
            continue

        try:
            deadline_date = datetime.strptime(deadline, "%Y-%m-%d").date()
        except ValueError:
            continue

        days_left = (deadline_date - today).days

        if days_left < 0:
            overdue_tasks.append((i, task))
        elif days_left <= 3:
            upcoming_tasks.append((i, task))

    print("\n========== TASK REMINDERS ==========")

    if overdue_tasks:
        print("\nOVERDUE TASKS:")

        for i, task in overdue_tasks:
            print(
                f"{i}. {task['name']} "
                f"- Deadline: {task['deadline']} "
                f"- Priority: {task.get('priority', 'Medium')} "
                f"- Category: {task.get('category', 'Other')} "
                f"- Progress: {get_task_progress(task)}%"
            )
    else:
        print("\nNo overdue tasks.")

    if upcoming_tasks:
        print("\nUPCOMING TASKS:")

        for i, task in upcoming_tasks:
            deadline_date = datetime.strptime(
                task["deadline"], "%Y-%m-%d"
            ).date()

            days_left = (deadline_date - today).days

            if days_left == 0:
                reminder = "Due today!"
            else:
                reminder = f"Due in {days_left} day(s)"

            print(
                f"{i}. {task['name']} "
                f"- Deadline: {task['deadline']} "
                f"- {reminder} "
                f"- Progress: {get_task_progress(task)}%"
            )
    else:
        print("\nNo upcoming deadlines within 3 days.")

    print("====================================")


def get_deadline():
    while True:
        deadline = input(
            "Enter deadline (YYYY-MM-DD) or press Enter to skip: "
        )

        if deadline == "":
            return ""

        try:
            datetime.strptime(deadline, "%Y-%m-%d")
            return deadline
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")


def get_priority():
    while True:
        print("\nSelect Task Priority:")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        choice = input("Enter priority choice: ")

        if choice == "1":
            return "High"
        elif choice == "2":
            return "Medium"
        elif choice == "3":
            return "Low"
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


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
    print("7. Edit Task")
    print("8. Search Task")
    print("9. Filter Tasks")
    print("10. Sort Tasks")


def show_statistics(tasks):
    total_tasks = len(tasks)
    completed_tasks = sum(
        1 for task in tasks if get_task_status(task) == "Completed"
    )
    pending_tasks = sum(
        1 for task in tasks if get_task_status(task) == "Pending"
    )
    in_progress_tasks = sum(
        1 for task in tasks if get_task_status(task) == "In Progress"
    )

    average_progress = (
        sum(get_task_progress(task) for task in tasks) / total_tasks
        if total_tasks > 0 else 0
    )

    print("\n========== TASK STATISTICS ==========")
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed Tasks: {completed_tasks}")
    print(f"In Progress Tasks: {in_progress_tasks}")
    print(f"Pending Tasks: {pending_tasks}")
    print(f"Overall Average Progress: {average_progress:.2f}%")
    print("=====================================")


def edit_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['name']}")

    try:
        task_number = int(input("Enter task number to edit: "))

        if 1 <= task_number <= len(tasks):
            task = tasks[task_number - 1]

            print("\nLeave a field blank to keep its current value.")

            new_name = input(
                f"Enter new task name ({task['name']}): "
            )
            if new_name.strip():
                task["name"] = new_name

            current_deadline = task.get("deadline", "")
            print(f"Current deadline: {current_deadline or 'No deadline'}")

            new_deadline = input(
                "Enter new deadline (YYYY-MM-DD), or press Enter to keep: "
            )

            if new_deadline != "":
                try:
                    datetime.strptime(new_deadline, "%Y-%m-%d")
                    task["deadline"] = new_deadline
                except ValueError:
                    print("Invalid date. Keeping the previous deadline.")

            print(f"Current priority: {task.get('priority', 'Medium')}")
            update_priority = input("Update priority? (y/n): ").lower()

            if update_priority == "y":
                task["priority"] = get_priority()

            print(f"Current category: {task.get('category', 'Other')}")
            update_category = input("Update category? (y/n): ").lower()

            if update_category == "y":
                task["category"] = get_category()

            # NEW FEATURE: Edit task description.
            current_description = task.get("description", "")
            print(
                f"Current description: "
                f"{current_description or 'No description'}"
            )

            update_description = input(
                "Update description? (y/n): "
            ).lower()

            if update_description == "y":
                task["description"] = input(
                    "Enter new task description: "
                ).strip()

            current_progress = get_task_progress(task)
            print(f"Current progress: {current_progress}%")
            update_progress = input("Update progress? (y/n): ").lower()

            if update_progress == "y":
                new_progress = get_progress()
                update_task_progress(task, new_progress)

            save_tasks(tasks)
            print("Task updated successfully!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def search_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    search_term = input("\nEnter task name or keyword to search: ")
    search_term = search_term.strip().lower()

    if not search_term:
        print("Please enter a search keyword.")
        return

    found_tasks = []

    for i, task in enumerate(tasks, start=1):
        if search_term in task["name"].lower():
            found_tasks.append((i, task))

    if found_tasks:
        print("\n========== SEARCH RESULTS ==========")

        for i, task in found_tasks:
            status = get_task_status(task)
            deadline = task.get("deadline", "") or "No deadline"
            priority = task.get("priority", "Medium")
            category = task.get("category", "Other")
            progress = get_task_progress(task)

            print(
                f"{i}. {task['name']} - {status} "
                f"- Deadline: {deadline} "
                f"- Priority: {priority} "
                f"- Category: {category} "
                f"- Progress: {progress}%"
            )
            display_task_description(task)

        print("====================================")
        print(f"Total matching tasks: {len(found_tasks)}")

    else:
        print("No matching tasks found.")


def filter_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n========== FILTER TASKS ==========")
    print("1. Filter by Status")
    print("2. Filter by Priority")
    print("3. Filter by Deadline")
    print("4. Filter by Category")

    choice = input("Choose filter type: ")

    filtered_tasks = []

    if choice == "1":
        print("\n1. Pending")
        print("2. Completed")

        status_choice = input("Choose task status: ")

        if status_choice == "1":
            filtered_tasks = [
                (i, task)
                for i, task in enumerate(tasks, start=1)
                if get_task_status(task) == "Pending"
            ]
            filter_name = "Pending Tasks"

        elif status_choice == "2":
            filtered_tasks = [
                (i, task)
                for i, task in enumerate(tasks, start=1)
                if get_task_status(task) == "Completed"
            ]
            filter_name = "Completed Tasks"

        else:
            print("Invalid status choice.")
            return

    elif choice == "2":
        print("\n1. High")
        print("2. Medium")
        print("3. Low")

        priority_choice = input("Choose task priority: ")

        priorities = {
            "1": "High",
            "2": "Medium",
            "3": "Low"
        }

        if priority_choice not in priorities:
            print("Invalid priority choice.")
            return

        selected_priority = priorities[priority_choice]

        filtered_tasks = [
            (i, task)
            for i, task in enumerate(tasks, start=1)
            if task.get("priority", "Medium") == selected_priority
        ]

        filter_name = f"{selected_priority} Priority Tasks"

    elif choice == "3":
        print("\n1. Tasks with Deadline")
        print("2. Tasks without Deadline")

        deadline_choice = input("Choose deadline filter: ")

        if deadline_choice == "1":
            filtered_tasks = [
                (i, task)
                for i, task in enumerate(tasks, start=1)
                if task.get("deadline", "")
            ]
            filter_name = "Tasks With Deadline"

        elif deadline_choice == "2":
            filtered_tasks = [
                (i, task)
                for i, task in enumerate(tasks, start=1)
                if not task.get("deadline", "")
            ]
            filter_name = "Tasks Without Deadline"

        else:
            print("Invalid deadline choice.")
            return

    elif choice == "4":
        selected_category = get_category()

        filtered_tasks = [
            (i, task)
            for i, task in enumerate(tasks, start=1)
            if task.get("category", "Other") == selected_category
        ]

        filter_name = f"{selected_category} Category Tasks"

    else:
        print("Invalid filter choice.")
        return

    if filtered_tasks:
        print(f"\n========== {filter_name.upper()} ==========")

        for i, task in filtered_tasks:
            status = get_task_status(task)
            deadline = task.get("deadline", "") or "No deadline"
            priority = task.get("priority", "Medium")
            category = task.get("category", "Other")
            progress = get_task_progress(task)

            print(
                f"{i}. {task['name']} - {status} "
                f"- Deadline: {deadline} "
                f"- Priority: {priority} "
                f"- Category: {category} "
                f"- Progress: {progress}%"
            )
            display_task_description(task)

        print("====================================")
        print(f"Total matching tasks: {len(filtered_tasks)}")

    else:
        print("No matching tasks found.")


def sort_tasks(tasks):
    if not tasks:
        print("\nNo tasks available to sort.")
        return

    print("\n========== SORT TASKS ==========")
    print("1. Sort by Priority (High to Low)")
    print("2. Sort by Deadline (Earliest First)")
    print("3. Sort by Status (Pending First)")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        priority_order = {
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        sorted_tasks = sorted(
            enumerate(tasks, start=1),
            key=lambda item: priority_order.get(
                item[1].get("priority", "Medium"), 2
            )
        )

    elif choice == "2":
        sorted_tasks = sorted(
            enumerate(tasks, start=1),
            key=lambda item: (
                item[1].get("deadline", "") == "",
                item[1].get("deadline", "")
            )
        )

    elif choice == "3":
        sorted_tasks = sorted(
            enumerate(tasks, start=1),
            key=lambda item: get_task_status(item[1]) == "Completed"
        )

    else:
        print("Invalid sorting choice.")
        return

    print("\n========== SORTED TASKS ==========")

    for i, task in sorted_tasks:
        status = get_task_status(task)
        deadline = task.get("deadline", "") or "No deadline"
        priority = task.get("priority", "Medium")
        category = task.get("category", "Other")
        progress = get_task_progress(task)

        print(
            f"{i}. {task['name']} - {status} "
            f"- Deadline: {deadline} "
            f"- Priority: {priority} "
            f"- Category: {category} "
            f"- Progress: {progress}%"
        )
        display_task_description(task)

    print("=================================")


def main():
    tasks = load_tasks()

    # Display deadline reminders when the program starts.
    check_deadline_reminders(tasks)

    while True:
        show_menu()
        choice = input("\nEnter your choice: ")

        if choice == "1":
            task_name = input("Enter your task: ")
            deadline = get_deadline()
            priority = get_priority()
            category = get_category()
            progress = get_progress()

            # NEW FEATURE: Ask for an optional task description.
            description = input(
                "Enter task description (optional): "
            ).strip()

            new_task = {
                "name": task_name,
                "completed": False,
                "deadline": deadline,
                "priority": priority,
                "category": category,
                "progress": 0,
                "description": description
            }

            update_task_progress(new_task, progress)
            tasks.append(new_task)

            save_tasks(tasks)
            print("Task added successfully!")

        elif choice == "2":
            if not tasks:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")

                for i, task in enumerate(tasks, start=1):
                    status = get_task_status(task)
                    deadline = task.get("deadline", "") or "No deadline"
                    priority = task.get("priority", "Medium")
                    category = task.get("category", "Other")
                    progress = get_task_progress(task)

                    print(
                        f"{i}. {task['name']} - {status} "
                        f"- Deadline: {deadline} "
                        f"- Priority: {priority} "
                        f"- Category: {category} "
                        f"- Progress: {progress}%"
                    )
                    display_task_description(task)

        elif choice == "3":
            if not tasks:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(
                        f"{i}. {task['name']} "
                        f"- Progress: {get_task_progress(task)}%"
                    )

                try:
                    task_number = int(
                        input("Enter task number to complete: ")
                    )

                    if 1 <= task_number <= len(tasks):
                        update_task_progress(
                            tasks[task_number - 1], 100
                        )
                        save_tasks(tasks)
                        print("Task marked as completed! Progress: 100%")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            if not tasks:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task['name']}")

                try:
                    task_number = int(
                        input("Enter task number to delete: ")
                    )

                    if 1 <= task_number <= len(tasks):
                        deleted_task = tasks.pop(task_number - 1)
                        save_tasks(tasks)

                        print(
                            f"Task '{deleted_task['name']}' "
                            "deleted successfully!"
                        )
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "5":
            show_statistics(tasks)

        elif choice == "6":
            print("Thank you for using Daily Task Manager!")
            break

        elif choice == "7":
            edit_task(tasks)

        elif choice == "8":
            search_tasks(tasks)

        elif choice == "9":
            filter_tasks(tasks)

        elif choice == "10":
            sort_tasks(tasks)

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
