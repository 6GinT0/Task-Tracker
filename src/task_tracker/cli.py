from pathlib import Path
from task_tracker.services.task_manager import TaskManager
from rich.console import Console
from rich.table import Table

status_mapping = {
    "pending": "[bold yellow]Pending[/bold yellow]",
    "in-progress": "[bold blue]In Progress[/bold blue]",
    "done": "[bold green]Done[/bold green]",
}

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
            estado_formateado = status_mapping.get(t["status"], t["status"])
            
            table.add_row(
                str(t["id"]),
                t["description"],
                estado_formateado,
                t["updatedAt"]
            )

        self.console.print(table)

    def add_task(self, description: str) -> None:
        self.task_manager.add(description)
        self.console.print(f"[green]Task added:[/green] {description}")

    def update_task(self, task_id: int, description: str) -> None:
        self.task_manager.update(task_id, description)
        self.console.print(f"[blue]Task {task_id} updated to:[/blue] {description}")

    def delete_task(self, task_id: int) -> None:
        self.task_manager.delete(task_id)
        self.console.print(f"[red]Task {task_id} deleted.[/red]")

    def mark_done(self, task_id: int) -> None:
        self.task_manager.mark_done(task_id)
        self.console.print(f"[green]Task {task_id} marked as done.[/green]")

    def mark_in_progress(self, task_id: int) -> None:
        self.task_manager.mark_in_progress(task_id)
        self.console.print(f"[blue]Task {task_id} marked as in progress.[/blue]")
