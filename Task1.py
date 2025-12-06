def display_menu():
    print("\nTo-do List Application")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks(tasks):
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("\nYour To-do List:")
        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{index}. {task['description']} - {status}")

def add_task(tasks):
    task_desc = input("Enter the task to add: ")
    task = {"description": task_desc, "completed": False}
    tasks.append(task)
    print("Task added successfully.")

def mark_task_completed(tasks):
    if not tasks:
        print("No tasks to mark as completed.")
        return
    view_tasks(tasks)
    try:
        task_number = int(input("Enter the task number to mark as completed: "))
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            print(f"Task '{tasks[task_number - 1]['description']}' marked as completed!")
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a valid task number.")

def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return
    view_tasks(tasks)
    try:
        task_number = int(input("Enter the task number to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(f"Task '{removed_task['description']}' deleted successfully.")
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a valid task number.")

def to_do_list_app():
    tasks = []
    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue

        if choice == 1:
            view_tasks(tasks)
        elif choice == 2:
            add_task(tasks)
        elif choice == 3:
            mark_task_completed(tasks)
        elif choice == 4:
            delete_task(tasks)
        elif choice == 5:
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

to_do_list_app()
