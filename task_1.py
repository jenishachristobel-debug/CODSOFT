# To-Do List Application
tasks = []
def show_tasks():
    if len(tasks) == 0:
        print("No tasks available")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(i, ".", task)
while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added successfully")
    elif choice == 2:
        show_tasks()
    elif choice == 3:
        show_tasks()
        index = int(input("Enter task number to update: "))
        new_task = input("Enter updated task: ")
        tasks[index-1] = new_task
        print("Task updated")
    elif choice == 4:
        show_tasks()
        index = int(input("Enter task number to delete: "))
        tasks.pop(index-1)
        print("Task deleted")
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")