import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("student_data.json")
DEFAULT_STUDENT = {
    "name": "Student",
    "project": "AI Internship Completion Advisor",
    "total_tasks": 10,
    "completed_tasks": 4,
    "days_left": 7,
    "hours_per_day": 2,
    "overdue_tasks": 1,
    "difficulty": "Medium",
    "challenge": "I need help planning my remaining tasks and documentation."
}

def load_student():
    if DATA_FILE.exists():
        try:
            return {**DEFAULT_STUDENT, **json.loads(DATA_FILE.read_text(encoding="utf-8"))}
        except (json.JSONDecodeError, OSError):
            pass
    return DEFAULT_STUDENT.copy()

def save_student(student):
    DATA_FILE.write_text(json.dumps(student, indent=2), encoding="utf-8")
