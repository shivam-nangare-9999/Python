
def todo_app():
    tasks = []  # Empty list

    print("----Welcome to the To-Do List App----")

    total_task = int(input("Enter How Many Tasks You Want to Add: "))

    for i in range(1, total_task + 1):
        task = input(f"Enter task {i}: ")
        tasks.append(task)

    print("\nThe tasks you entered are:")
    for t in tasks:
        print(t)

    while True:
        operation = int(input(
            "\nEnter 1 to add task, "
            "2 to update task, "
            "3 to delete task, "
            "4 to view tasks, "
            "5 to exit: "
        ))

        if operation == 1:
            task = input("Enter the task you want to add: ")
            tasks.append(task)
            print("Task added successfully!")

        elif operation == 2:
            old_task = input("Enter the task you want to update: ")

            if old_task in tasks:
                new_task = input("Enter the new task: ")
                index = tasks.index(old_task)
                tasks[index] = new_task
                print("Task updated successfully!")
            else:
                print("Task not found.")

        elif operation == 3:
            task = input("Enter the task you want to delete: ")

            if task in tasks:
                tasks.remove(task)
                print("Task deleted successfully!")
            else:
                print("Task not found.")

        elif operation == 4:
            print("\nYour To-Do List:")

            if len(tasks) == 0:
                print("No tasks available.")
            else:
                for task in tasks:
                    print(task)

        elif operation == 5:
            print("Thank you for using To-Do List App!")
            break

        else:
            print("Invalid operation. Please try again.")


todo_app()