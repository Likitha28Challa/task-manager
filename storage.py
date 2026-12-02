
import json
from pathlib import Path

FILE = Path(__file__).resolve().parent / "tasks.json"

def load_tasks():
    if not FILE.exists():
        return []

    with FILE.open("r", encoding="utf-8") as file:
        return json.load(file)

def save_tasks(tasks):
    with FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

