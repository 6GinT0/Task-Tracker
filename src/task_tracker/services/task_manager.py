from task_tracker.domain.task import Task
import task_tracker.storage.json_storage as jst
from datetime import datetime

class TaskManager:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        self.tasks = self.load_tasks()

    def load_tasks(self) -> list:
        return jst.load_tasks(self.storage_path)

    def add(self, description: str) -> None:
        datetime_now = datetime.now().strftime("%d/%m/%Y %H:%M")

        task = Task(
            id=max((t["id"] for t in self.tasks), default=0) + 1,
            description=description,
            status="pending",
            createdAt=datetime_now,
            updatedAt=datetime_now
        )

        self.tasks.append(task.to_dict())

        jst.save_tasks(self.storage_path, self.tasks)

    def update(self, task_id: int, description: str) -> None:
        task = next((t for t in self.tasks if t["id"] == task_id), None)

        if task:
            task["description"] = description
            task["updatedAt"] = datetime.now().strftime("%d/%m/%Y %H:%M")

            jst.save_tasks(self.storage_path, self.tasks)

    def delete(self, task_id: int) -> None:
        self.tasks = [t for t in self.tasks if t["id"] != task_id]

        jst.save_tasks(self.storage_path, self.tasks)

    def mark_done(self, task_id: int) -> None:
        task = next((t for t in self.tasks if t["id"] == task_id), None)

        if task:
            task["status"] = "done"
            task["updatedAt"] = datetime.now().strftime("%d/%m/%Y %H:%M")

            jst.save_tasks(self.storage_path, self.tasks)

    def mark_in_progress(self, task_id: int) -> None:
        task = next((t for t in self.tasks if t["id"] == task_id), None)

        if task:
            task["status"] = "in-progress"
            task["updatedAt"] = datetime.now().strftime("%d/%m/%Y %H:%M")

            jst.save_tasks(self.storage_path, self.tasks)

    def list_by_status(self, status: str) -> list:
        if not status:
            return self.tasks
        
        return [t for t in self.tasks if t["status"] == status]