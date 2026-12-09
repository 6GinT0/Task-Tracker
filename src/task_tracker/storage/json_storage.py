import json
from pathlib import Path


def load_tasks(path: str) -> list:
    route = Path(path)

    if not route.exists():
        with route.open("w", encoding="utf-8") as file:
            json.dump([], file, indent=4, ensure_ascii=False)
        return []

    try:
        with route.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if data else []
    except (OSError, json.JSONDecodeError):
        return []


def save_tasks(path: str, tasks: list) -> None:
    route = Path(path)
    with route.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)
