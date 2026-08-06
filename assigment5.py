
# 1. Design a log analyzer that reads a large log file line by line and prints the top 5 IP addresses with the highest number of requests without loading the entire file into memory.
# 2. Write a Python program to detect duplicate records in a list of employee dictionaries based on Employee ID.


employees = [
    {"id": 101, "name": "Rafiya"},
    {"id": 102, "name": "Kowsar"},
    {"id": 101, "name": "Rafiyashaik"},
    {"id": 103, "name": "Preethi"},
    {"id": 102, "name": "Kowsarshaik"},
    {"id": 104, "name": "Srilakshmi"}
]

ids = []

print("Duplicate Employee Records:")

for employee in employees:
    if employee["id"] not in ids:
        ids.append(employee["id"])
    else:
        print(employee)


# 3. Create a function that safely reads a CSV file and handles all possible exceptions while returning valid rows only.

# 4. Implement a simple task scheduler using only Python lists, dictionaries, and functions (no external libraries).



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


# 5. Write a program to process 1 million numbers from a text file and print the second largest unique value using minimum memory.

def second_largest(filename):
    largest = None
    second = None

    try:
        file = open(filename, "r")

        for line in file:
            num = int(line)

            if largest is None or num > largest:
                second = largest
                largest = num

            elif num != largest and (second is None or num > second):
                second = num
           

        file.close()

        print("Second Largest Number =", second)
        print("Largest Number =", largest)

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


second_largest("numbers.txt")


# 6. Develop a menu-driven banking system supporting account creation, deposit, withdrawal, balance enquiry, and transaction history using file handling.

def create_account():
    acc = input("Enter Account Number: ")
    name = input("Enter Name: ")
    balance = 0

    file = open("bank.txt", "a")
    file.write(acc + "," + name + "," + str(balance) + "\n")
    file.close()

    print("Account Created Successfully!")

def deposit():
    acc = input("Enter Account Number: ")
    amount = int(input("Enter Deposit Amount: "))

    file = open("bank.txt", "r")
    data = file.readlines()
    file.close()

    file = open("bank.txt", "w")

    for line in data:
        record = line.strip().split(",")

        if record[0] == acc:
            record[2] = str(int(record[2]) + amount)

        file.write(",".join(record) + "\n")

    file.close()
    print("Amount Deposited Successfully!")

def withdraw():
    acc = input("Enter Account Number: ")
    amount = int(input("Enter Withdraw Amount: "))

    file = open("bank.txt", "r")
    data = file.readlines()
    file.close()

    file = open("bank.txt", "w")

    for line in data:
        record = line.strip().split(",")

        if record[0] == acc:
            if int(record[2]) >= amount:
                record[2] = str(int(record[2]) - amount)
            else:
                print("Insufficient Balance")

        file.write(",".join(record) + "\n")

    file.close()

def balance():
    acc = input("Enter Account Number: ")

    file = open("bank.txt", "r")

    for line in file:
        record = line.strip().split(",")

        if record[0] == acc:
            print("Balance =", record[2])

    file.close()

def history():
    file = open("bank.txt", "r")

    print("\nAccount Details")
    for line in file:
        print(line.strip())

    file.close()

while True:
    print("\n----- BANK MENU -----")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Balance Enquiry")
    print("5. Transaction History")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        create_account()

    elif choice == 2:
        deposit()

    elif choice == 3:
        withdraw()

    elif choice == 4:
        balance()

    elif choice == 5:
        history()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")


# 7. Implement a student result processing system that calculates ranks while handling ties correctly.


students = {
    "Rafiya": 90,
    "Kowsar": 85,
    "Preethi": 90,
    "Srilakshmi": 80,
    "Anusha": 75
}


sorted_students = sorted(students.items(), key=lambda x: x[1], reverse=True)

rank = 1
previous_marks = None

print("Name Marks Rank")

for i in range(len(sorted_students)):
    name = sorted_students[i][0]
    marks = sorted_students[i][1]

    if marks != previous_marks:
        rank = i + 1

    print(name, marks, rank)

    previous_marks = marks

# 8. Write a recursive function to search for a file in nested directories and return all matching file paths.
# 9. Create a Python program that validates password strength using only string methods and loops (no regex).
def check_password(password):
    upper = 0
    lower = 0
    digit = 0
    special = 0

    for ch in password:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digit += 1
        else:
            special += 1

    if len(password) >= 8 and upper > 0 and lower > 0 and digit > 0 and special > 0:
        print("Strong Password")

    elif len(password) < 8:
        print("Password should be at least 8 characters long")

    else:
        print("Weak Password")


password = input("Enter Password: ")
check_password(password)