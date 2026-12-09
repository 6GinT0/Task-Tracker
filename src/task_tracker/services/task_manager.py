from datetime import datetime

import task_tracker.storage.json_storage as jst
from task_tracker.domain.task import Task, TaskStatus


class TaskManager:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        self.tasks: list[Task] = self._load_tasks()

    def _load_tasks(self) -> list[Task]:
        raw = jst.load_tasks(self.storage_path)
        return [Task.from_dict(t) for t in raw] if raw else []

    def add(self, description: str) -> Task:
        if not description or not description.strip():
            raise ValueError("Description cannot be empty")

        task = Task(
            id=max((t.id for t in self.tasks), default=0) + 1,
            description=description.strip(),
            status=TaskStatus.PENDING,
            created_at=datetime.now().strftime("%d/%m/%Y %H:%M"),
            updated_at=datetime.now().strftime("%d/%m/%Y %H:%M"),
        )

        self.tasks.append(task)
        self._save_tasks()
        return task

    def update(self, task_id: int, description: str) -> None:
        if not description or not description.strip():
            raise ValueError("Description cannot be empty")

        task = self._find_task(task_id)
        task.description = description.strip()
        task.updated_at = datetime.now().strftime("%d/%m/%Y %H:%M")
        self._save_tasks()

    def delete(self, task_id: int) -> bool:
        task = self._find_task(task_id, raise_error=False)
        if not task:
            return False
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self._save_tasks()
        return True

    def mark_done(self, task_id: int) -> Task:
        task = self._find_task(task_id)
        task = task.mark_done()
        self.tasks = [t if t.id != task.id else task for t in self.tasks]
        self._save_tasks()
        return task

    def mark_in_progress(self, task_id: int) -> Task:
        task = self._find_task(task_id)
        task = task.mark_in_progress()
        self.tasks = [t if t.id != task.id else task for t in self.tasks]
        self._save_tasks()
        return task

    def list_by_status(self, status: str | None) -> list[Task]:
        if not status:
            return self.tasks

        try:
            task_status = TaskStatus(status)
        except ValueError:
            return []

        return [t for t in self.tasks if t.status == task_status]

    def _find_task(self, task_id: int, raise_error: bool = True) -> Task:
        task = next((t for t in self.tasks if t.id == task_id), None)
        if not task and raise_error:
            raise ValueError(f"Task {task_id} not found")
        if not task:
            return None  # pragma: no cover
        return task

    def _save_tasks(self) -> None:
        jst.save_tasks(self.storage_path, [t.to_dict() for t in self.tasks])
