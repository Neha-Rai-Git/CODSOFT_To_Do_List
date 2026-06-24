tasks = []


def create_tasks():
    task = input("Enter task:")
    tasks.append(task)
    print("Task created successfully!")


def update_tasks():
    if len(tasks) == 0:
        print("No tasks available!")
    else:
        for i in range(len(tasks)):
            print(i+1, ".", tasks[i])
        num = int(input("Enter the number of list to update:"))
        if 1 <= num <= len(tasks):
            new_task = input("Enter the new task:")
            tasks[num-1] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task Number")


def track_tasks():
    if len(tasks) == 0:
        print("No tasks available!")
    else:
        for i in range(len(tasks)):
            print(i+1, ".", tasks[i])


def delete_tasks():
    if len(tasks) == 0:
        print("No tasks available!")
    else:
        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])

        num = int(input("Enter the task number to delete: "))

        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number!")


def exist_tasks():
    print("Thank you for visiting!")
    exit()


while True:
    print("\n")
    print("=" * 40)
    print("       TO-DO LIST APPLICATION")
    print("=" * 40)
    print("""
╔══════════════════════╗
║      TO-DO LIST      ║
╠══════════════════════╣
║ 1. Create Task       ║
║ 2. Update Task       ║
║ 3. Track Progress    ║
║ 4. Delete Task       ║
║ 5. Exit              ║
╚══════════════════════╝
""")

    choice = input("Enter your choice: ")
    print(f"Total Tasks: {len(tasks)}")

    if choice == "1":
        create_tasks()

    elif choice == "2":
        update_tasks()

    elif choice == "3":
        track_tasks()

    elif choice == "4":
        delete_tasks()

    elif choice == "5":
        exist_tasks()
    else:
        print("Invalid choice")
