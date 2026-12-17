
# validation.py

from datetime import datetime


def validate_task_title(title):
    """Validate that the task title is not empty."""

    if not isinstance(title, str) or not title.strip():
        print("Error: Task title cannot be empty.")
        return False

    return True


def validate_task_description(description):
    """Validate that the task description is not empty."""

    if not isinstance(description, str) or not description.strip():
        print("Error: Task description cannot be empty.")
        return False

    return True


def validate_due_date(due_date):
    """Validate the due date using YYYY-MM-DD format."""

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except (ValueError, TypeError):
        print("Error: Invalid due date. Use YYYY-MM-DD format.")
        return False
