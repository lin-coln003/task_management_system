
from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Invalid title")

    if len(title) < 1:
        raise ValueError("Task title cannot be empty.")

    return True



def validate_task_description(description):
    """Validate task description."""

    if not isinstance(description, str):
        raise ValueError("Description must be a string.")

    if len(description) == 0:
        raise ValueError("Description cannot be empty.")

    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")

    return True



def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Invalid due date")

    if len(due_date) < 1:
        raise ValueError("Due date cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    return True
