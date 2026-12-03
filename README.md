
# Daily Task Manager

A beginner-friendly Python console application that helps users organize daily tasks, track their progress, and view task statistics.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Save tasks permanently using JSON
- View task statistics
- Calculate task completion percentage
- Unit testing using Python unittest

## Technologies Used

- Python 3.12
- JSON
- Unittest

## Project Structure

daily-task-manager/
│
├── main.py
├── test_main.py
├── tasks.json
├── .gitignore
└── README.md

Note: tasks.json is generated automatically when the application saves tasks. It is excluded from GitHub using .gitignore.

## Requirements

- Python 3.12 or later
- Visual Studio Code (recommended)

## How to Run

1. Clone the repository:

   git clone https://github.com/smriti-25/daily-task-manager.git

2. Open the project folder:

   cd daily-task-manager

3. Run the application:

   python main.py

## Application Menu

1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Task Statistics
6. Exit

## Run Unit Tests

Execute:

python -m unittest test_main.py -v

The tests verify task counts and completion percentage calculations.

## Future Improvements

- Add task deadlines
- Add task priorities
- Search tasks
- Create a graphical user interface

## Author

Smriti Gupta
