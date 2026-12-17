


from datetime import datetime


from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


tasks = []




def add_task(title, description, due_date):

    try:
        # Validate task details
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

        
        task = {
            "title": title.strip(),
            "description": description.strip(),
            "due_date": due_date,
            "completed": False
        }

        
        tasks.append(task)

        print("Task added successfully!")

    except ValueError as error:
        print(f"Error: {error}")



def mark_task_as_complete(index, tasks=tasks):

    try:
        index = int(index)

        
        if index < 1 or index > len(tasks):
            print("Error: Invalid task number.")
            return

        
        task = tasks[index - 1]

        if task["completed"]:
            print("This task is already completed.")
        else:
            task["completed"] = True
            print("Task marked as complete!")

    except (ValueError, TypeError):
        print("Error: Please enter a valid task number.")



def view_pending_tasks(tasks=tasks):

    print("\n--- Pending Tasks ---")

    pending_found = False

    for index, task in enumerate(tasks, start=1):

        if not task["completed"]:
            pending_found = True

            print(f"\nTask Number: {index}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")
            print("Status: Pending")

    if not pending_found:
        print("No pending tasks available.")



def calculate_progress(tasks=tasks):

    total_tasks = len(tasks)

    if total_tasks == 0:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )

        progress = (completed_tasks / total_tasks) * 100

    return progress
