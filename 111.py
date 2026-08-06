
tasks = []

def add_task():
    name = input("Enter Task Name: ")
    task = {
        "Task": name,
        "Status": "Pending"
    }
    tasks.append(task)
    print("Task Added Successfully!")


def view_tasks():
    if len(tasks) == 0:
        print("No Tasks Available!")
    else:
        print("\nTask List:")
        for i in range(len(tasks)):
            print(i + 1, tasks[i]["Task"], "-", tasks[i]["Status"])

def update_task():
    view_tasks()
    n = int(input("Enter Task Number to Update: "))
    if n in tasks:
        new_task = input("Enter New Task Name: ")
        tasks[n - 1]["Task"] = new_task
        print("Task Updated Successfully!")
    else:
        print("Invalid Task Number!")

def complete_task():
    view_tasks()
    n = int(input("Enter Task Number to Complete: "))
    if n in tasks:
        tasks[n - 1]["Status"] = "Completed"
        print("Task Marked as Completed!")
    else:
        print("Invalid Task Number!")

# Delete Task
def delete_task():
    view_tasks()
    n = int(input("Enter Task Number to Delete: "))
    if n in tasks:
        tasks.pop(n - 1)
        print("Task Deleted Successfully!")
    else:
        print("Invalid Task Number!")

while True:
    print("\n----------Task  ----------")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_task()

    elif choice == 2:
        view_tasks()

    elif choice == 3:
        update_task()

    elif choice == 4:
        complete_task()

    elif choice == 5:
        delete_task()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
