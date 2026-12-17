

from datetime import datetime


def validate_task_title(title):
    """Validate task title."""

    if not isinstance(title, str):
        raise ValueError("Title must be a string.")

    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) == 0:
        raise ValueError("Task title cannot contain only spaces.")

    return True


def validate_task_description(description):
    """Validate task description."""

    if not isinstance(description, str):
        raise ValueError("Description must be a string.")

    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")

    if len(description.strip()) == 0:
        raise ValueError("Description cannot contain only spaces.")

    return True


def validate_due_date(due_date):
    """Validate due date."""

    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string.")

    if len(due_date) == 0:
        raise ValueError("Due date cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")

    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    return True
