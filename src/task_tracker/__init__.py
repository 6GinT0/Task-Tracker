from task_tracker.cli import CLI
from task_tracker.services.parser import Parser


def main() -> None:
    cli = CLI()
    parser = Parser()

    dispatcher = {
        "add": cli.add_task,
        "update": cli.update_task,
        "mark-done": cli.mark_done,
        "mark-in-progress": cli.mark_in_progress,
        "delete": cli.delete_task,
        "list": cli.show_tasks,
    }

    parser.execute(dispatcher)
