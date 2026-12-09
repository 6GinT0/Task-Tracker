from pathlib import Path

from rich.console import Console
from rich.table import Table

from task_tracker.domain.task import TaskStatus
from task_tracker.services.task_manager import TaskManager


class CLI:
    console = Console()
    base_dir = Path(__file__).resolve().parent
    storage_path = base_dir / "storage" / "tasks.json"

    def __init__(self):
        self.task_manager = TaskManager(str(self.storage_path))

    def show_tasks(self, status: str) -> None:
        tasks = self.task_manager.list_by_status(status)

        if not tasks:
            self.console.print("[yellow]No tasks to display.[/yellow]")
            return

        table = Table(show_lines=True, expand=True)

        table.add_column("ID", justify="center", style="cyan", no_wrap=True)
        table.add_column("Description", style="white")
        table.add_column("Status", justify="center")
        table.add_column("Last Updated", justify="center", style="magenta")

        for t in tasks:
            estado_formateado = TaskStatus(t.status).formatted()

            table.add_row(str(t.id), t.description, estado_formateado, t.updated_at)

        self.console.print(table)

    def add_task(self, description: str) -> None:
        self.task_manager.add(description)
        self.console.print(f"[green]Task added:[/green] {description}")

    def update_task(self, task_id: int, description: str) -> None:
        try:
            self.task_manager.update(task_id, description)
            self.console.print(f"[blue]Task {task_id} updated to:[/blue] {description}")
        except ValueError as e:
            self.console.print(f"[red]{e}[/red]")

    def delete_task(self, task_id: int) -> None:
        success = self.task_manager.delete(task_id)
        if success:
            self.console.print(f"[red]Task {task_id} deleted.[/red]")
        else:
            self.console.print(f"[red]Task {task_id} not found.[/red]")

    def mark_done(self, task_id: int) -> None:
        try:
            self.task_manager.mark_done(task_id)
            self.console.print(f"[green]Task {task_id} marked as done.[/green]")
        except ValueError as e:
            self.console.print(f"[red]{e}[/red]")

    def mark_in_progress(self, task_id: int) -> None:
        try:
            self.task_manager.mark_in_progress(task_id)
            self.console.print(f"[blue]Task {task_id} marked as in progress.[/blue]")
        except ValueError as e:
            self.console.print(f"[red]{e}[/red]")
