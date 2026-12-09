import argparse
from collections.abc import Callable


class Parser:
    def __init__(self):
        self.parser = argparse.ArgumentParser(
            prog="task-tracker", description="Task Tracker CLI"
        )
        subparsers = self.parser.add_subparsers(
            dest="command", help="Available commands", required=True
        )

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("description", type=str, help="Description of the task")

        # Update command
        update_parser = subparsers.add_parser("update", help="Update an existing task")
        update_parser.add_argument("task_id", type=int, help="ID of the task to update")
        update_parser.add_argument(
            "description", type=str, help="New description of the task"
        )

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete an existing task")
        delete_parser.add_argument("task_id", type=int, help="ID of the task to delete")

        # Mark done command
        mark_done_parser = subparsers.add_parser(
            "mark-done", help="Mark a task as done"
        )
        mark_done_parser.add_argument(
            "task_id", type=int, help="ID of the task to mark as done"
        )

        # Mark in progress command
        mark_in_progress_parser = subparsers.add_parser(
            "mark-in-progress", help="Mark a task as in progress"
        )
        mark_in_progress_parser.add_argument(
            "task_id", type=int, help="ID of the task to mark as in progress"
        )

        # List command
        list_parser = subparsers.add_parser("list", help="List tasks by status")
        list_parser.add_argument(
            "status",
            nargs="?",
            type=str,
            choices=["pending", "in-progress", "done"],
            help="Status of the tasks to list",
        )

    def execute(self, dispatcher: dict[str, Callable]) -> None:
        args = vars(self.parser.parse_args())
        command = args.pop("command")

        if command not in dispatcher:
            print(f"Unknown command: {command}")
            self.parser.print_help()
            return

        try:
            dispatcher[command](**args)
        except TypeError as e:
            print(f"Error executing command: {e}")
            self.parser.print_help()
