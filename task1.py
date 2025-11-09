# Task 1: TO-DO LIST

def display_tasks(tasks):
    """Displays the list of tasks."""
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            # Show task status (Done or Pending)
            status = "Done" if task["completed"] else "Pending"
            print(f"  {i}. {task['task']} [{status}]")

def add_task(tasks):
    """Adds a new task to the list."""
    task_name = input("Enter the task: ")
    task = {"task": task_name, "completed": False}
    tasks.append(task)
    print(f"Task '{task_name}' added to the list.")

def mark_completed(tasks):
    """Marks a specific task as completed."""
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the task number to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print(f"Task {task_num} marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def remove_task(tasks):
    """Removes a specific task from the list."""
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task['task']}' removed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """Main function to run the To-Do List app."""
    tasks = []  # List to store task dictionaries

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as completed")
        print("4. Remove task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_completed(tasks)
        elif choice == '4':
            remove_task(tasks)
        elif choice == '5':
            print("Exiting the To-Do List app. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()# task 1: to do list

def display_tasks(tasks):
    
    if not tasks:
        print("to-do list is empty.")
    else:
        print("to do list:")
        for i, task in enumerate(tasks, start=1):
            
            status = "done" if task["completed"] else "pending"
            print(f"  {i}. {task['task']} [{status}]")

def add_task(tasks):
    
    task_name = input("enter the task: ")
    task = {"task": task_name, "completed": False}
    tasks.append(task)
    print(f"Task '{task_name}' added to list.")

def mark_completed(tasks):
    
    display_tasks(tasks)
    try:
        task_num = int(input("enter the task number to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print(f"Task {task_num} marked as completed.")
        else:
            print("invalid task number.")
    except ValueError:
        print("invalid input. Please enter  number.")

def remove_task(tasks):
    
    display_tasks(tasks)
    try:
        task_num = int(input("enter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task['task']}' removed.")
        else:
            print("invalid task number.")
    except ValueError:
        print("invalid input. Please enter a number.")

def taskfunc():
    
    tasks = [] 

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as completed")
        print("4. Remove task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_completed(tasks)
        elif choice == '4':
   
            remove_task(tasks)
        elif choice == '5':
            print("exiting the To-Do List app. Goodbye!")
            break
        else:
            print("invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    taskfunc()