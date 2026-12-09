from pathlib import Path
import json

def load_tasks(path: str) -> list:
    route = Path(path)

    if not route.exists():
        with route.open("w", encoding="utf-8") as file:
            json.dump([], file, indent=4, ensure_ascii=False)

            return []
    else:
        with route.open("r", encoding="utf-8") as file:
            return json.load(file) 

def save_tasks(path: str, tasks: list) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)