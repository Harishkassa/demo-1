import json
from pathlib import Path

DB = Path("tasks.json")


def load():
    if not DB.exists():
        return []
    return json.loads(DB.read_text())


def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2))


def add_task(title):
    tasks = load()
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    save(tasks)


def list_tasks():
    return load()


def complete_task(task_id):
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
    save(tasks)
    