from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    DONE = "done"

    def __str__(self) -> str:
        return self.value

    def formatted(self) -> str:
        mapping = {
            TaskStatus.PENDING: "[bold yellow]Pending[/bold yellow]",
            TaskStatus.IN_PROGRESS: "[bold blue]In Progress[/bold blue]",
            TaskStatus.DONE: "[bold green]Done[/bold green]",
        }
        return mapping[self]


@dataclass
class Task:
    id: int
    description: str
    status: TaskStatus
    created_at: str
    updated_at: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status.value,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            id=data["id"],
            description=data["description"],
            status=TaskStatus(data["status"]),
            created_at=data["createdAt"],
            updated_at=data["updatedAt"],
        )

    def mark_done(self) -> "Task":
        return Task(
            id=self.id,
            description=self.description,
            status=TaskStatus.DONE,
            created_at=self.created_at,
            updated_at=datetime.now().strftime("%d/%m/%Y %H:%M"),
        )

    def mark_in_progress(self) -> "Task":
        return Task(
            id=self.id,
            description=self.description,
            status=TaskStatus.IN_PROGRESS,
            created_at=self.created_at,
            updated_at=datetime.now().strftime("%d/%m/%Y %H:%M"),
        )
