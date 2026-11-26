
def show_menu():
    print("\n================================")
    print("       DAILY TASK MANAGER")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")


def main():
    tasks = []

    while True:
        show_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print("Task added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")

        elif choice == "3":
            print("Thank you for using Daily Task Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
