task = []


def show_menu():
    print("TO DO LIST")
    print("1. Add a task")
    print("2. View task")
    print("3. Delete a task")
    print("4. Exit")

def add_task():
    new_task=input("Enter a task:")
    task.append(new_task)
    print(f"Task '{new_task}' added!")

def view_task():
    if not task:
        print("No tasks in list")
    else:
        print("Your Tasks:")

    for i, t in enumerate(task,start=1):
        print(f"{i}. {t}")
        
def delete_task():
    view_task()
    if task:
        try:
            task_no = int(input("Enter task number to delete: "))
            removed = task.pop(task_no - 1)
            print(f"Removed: {removed}")
        except (ValueError, IndexError):
            print("Invalid input! Try again.")

while True:
    show_menu()
    choice = input("Enter your choice(1-4): ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")