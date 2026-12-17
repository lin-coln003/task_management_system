
# main.py

from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)


def main():

    print("====================================")
    print("       TASK MANAGEMENT SYSTEM")
    print("====================================")

    while True:

        print("\nPlease select an option:")
        print("1. Add a Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Calculate Task Progress")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n--- Add New Task ---")

            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            add_task(title, description, due_date)

        elif choice == "2":

            title = input("Enter the task title to complete: ")

            mark_task_as_complete(title)

        elif choice == "3":

            view_pending_tasks()

        elif choice == "4":

            calculate_progress()

        elif choice == "5":

            print("\nThank you for using the Task Management System!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
