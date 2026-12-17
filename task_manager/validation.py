
# validation.py

from datetime import datetime


def validate_task_title(title):
    """Validate the task title."""

    if not title or not title.strip():
        print("Error: Task title cannot be empty.")
        return False

    return True


def validate_task_description(description):
    """Validate the task description."""

    if not description or not description.strip():
        print("Error: Task description cannot be empty.")
        return False

    return True


def validate_due_date(due_date):
    """Validate the due date format (YYYY-MM-DD)."""

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except (ValueError, TypeError):
        print("Error: Invalid date. Use YYYY-MM-DD format.")
        return False
