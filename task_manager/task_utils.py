
# task_utils.py

from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# List to store tasks
tasks = []


def add_task(title, description, due_date):
    """Add a new task after validating user input."""

    if not validate_task_title(title):
        return

    if not validate_task_description(description):
        return

    if not validate_due_date(due_date):
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)

    print("\nTask added successfully!")


def mark_task_as_complete(title):
    """Mark a task as complete using its title."""

    for task in tasks:

        if task["title"].lower() == title.lower():

            if task["completed"]:
                print("\nThis task is already completed.")

            else:
                task["completed"] = True
                print(f"\nTask '{title}' marked as complete!")

            return

    print("\nTask not found.")


def view_pending_tasks():
    """Display all tasks that are not completed."""

    pending_tasks = [
        task for task in tasks if not task["completed"]
    ]

    if not pending_tasks:
        print("\nNo pending tasks available.")
        return

    print("\n========== PENDING TASKS ==========")

    for task in pending_tasks:
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")
        print("Status: Pending")
        print("-----------------------------------")


def calculate_progress():
    """Calculate and display task completion progress."""

    total_tasks = len(tasks)

    if total_tasks == 0:
        print("\nNo tasks available to calculate progress.")
        return

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    progress = (completed_tasks / total_tasks) * 100

    print("\n========== TASK PROGRESS ==========")
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed Tasks: {completed_tasks}")
    print(f"Pending Tasks: {pending_tasks}")
    print(f"Completion Progress: {progress:.2f}%")
    print("-----------------------------------")
