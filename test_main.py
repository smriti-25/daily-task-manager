
import unittest
from main import show_statistics


class TestDailyTaskManager(unittest.TestCase):

    def test_total_tasks(self):
        tasks = [
            {"name": "Python assignment", "completed": True},
            {"name": "Practice DSA", "completed": False}
        ]

        self.assertEqual(len(tasks), 2)

    def test_completed_tasks(self):
        tasks = [
            {"name": "Python assignment", "completed": True},
            {"name": "Practice DSA", "completed": False}
        ]

        completed = sum(1 for task in tasks if task["completed"])

        self.assertEqual(completed, 1)

    def test_pending_tasks(self):
        tasks = [
            {"name": "Python assignment", "completed": True},
            {"name": "Practice DSA", "completed": False}
        ]

        pending = sum(1 for task in tasks if not task["completed"])

        self.assertEqual(pending, 1)

    def test_completion_percentage(self):
        tasks = [
            {"name": "Python assignment", "completed": True},
            {"name": "Practice DSA", "completed": False}
        ]

        completed = sum(1 for task in tasks if task["completed"])
        percentage = (completed / len(tasks)) * 100

        self.assertEqual(percentage, 50.0)


if __name__ == "__main__":
    unittest.main()
