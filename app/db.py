import json
import os
from typing import Dict, Any

DB_FILE = "user_progress.json"

def load_db() -> Dict[str, Any]:
    if not os.path.exists(DB_FILE):
        return {"progress": {}}
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"progress": {}}

def save_db(data: Dict[str, Any]):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def save_progress(lesson_id: str, code: str, history: list, status: str = "in_progress"):
    db = load_db()
    db["progress"][lesson_id] = {
        "code": code,
        "history": history,
        "status": status
    }
    save_db(db)

def get_progress(lesson_id: str):
    db = load_db()
    return db["progress"].get(lesson_id)

def get_all_progress():
    db = load_db()
    return db["progress"]
