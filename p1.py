import os
from datetime import datetime

def get_filename():
    return datetime.now().strftime("%Y-%m-%d") + ".txt"

def add_task(task):
    filename = get_filename()
    with open(filename, "a") as f:
        f.write(task.strip() + "\n")
    print(f"Task added: {task}")

def view_tasks():
    filename = get_filename()
    if not os.path.exists(filename):
        print("No tasks for today.")
        return
    with open(filename, "r") as f:
        tasks = f.readlines()
    if not tasks:
        print("No tasks for today.")
    else:
        print("Today's Tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task.strip()}")

def delete_task(task_number):
    filename = get_filename()
    if not os.path.exists(filename):
        print("No tasks to delete.")
        return
    with open(filename, "r") as f:
        tasks = f.readlines()
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        with open(filename, "w") as f:
            f.writelines(tasks)
        print(f"Deleted task #{task_number}: {removed.strip()}")
    else:
        print("Invalid task number.")

# Example interaction
if __name__ == "__main__":
    while True:
        print("\nOptions: add / view / delete / exit")
        choice = input("Choose an option: ").strip().lower()
        if choice == "add":
            task = input("Enter task: ")
            add_task(task)
        elif choice == "view":
            view_tasks()
        elif choice == "delete":
            try:
                num = int(input("Enter task number to delete: "))
                delete_task(num)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "exit":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")
