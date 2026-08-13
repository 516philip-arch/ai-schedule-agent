from datetime import datetime
import json
from pathlib import Path


TASKS_FILE = Path("tasks.json")


def get_current_time():
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")


def add_task(title, duration, date):
    if TASKS_FILE.exists():
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)
    else:
        tasks = []

    task = {
        "title": title,
        "duration": duration,
        "date": date
    }

    tasks.append(task)

    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

    return task


def get_tasks(date):
    if not TASKS_FILE.exists():
        return []

    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    return [
        task
        for task in tasks
        if task["date"] == date
    ]