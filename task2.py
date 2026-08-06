# # 1. Write a function to display a student's name and age using positional arguments
# def student(name,age):
#     return f"this is positional argument example:{name},{age}"
# print(student("riya",20))

# # 2. Write a function to calculate the sum of two numbers using keyword arguments.
# def adds(a,b):
#     return f"this is keyword argument example:{a+b}"
# print(adds(b=3,a=5))

# # 3. Create a function to display employee details with a default salary of 25000.
# def employee(name,salary=25000):
#     return f"this is keyword default example:{name},{salary}"

# print(employee("rafiya"))


# # 4. Write a function that accepts any number of marks using *args and displays the total.

# def total(*marks):
#     total=sum(marks)
#     print(f"total marks using *args:{total}")

# total(10,20,30,40)

# # 5. Create a function to accept any number of skills using *args and display each skill.
# def total_skills(*skills):
#     print("skill list:")
#     for skill in skills:
#         print(f"this is *args:{skill}")
# total_skills("python","sql","html","css","js")

# # 6. Write a function to accept employee information using **kwargs.

# def info_employee(**info):
#     for key,value in info.items():

#         print(f"this is **kwargs:{key,value}")
# info_employee(name="rafiya",role="IT",id=101)

# # 7. Create a function to display customer order details using positional, default, *args, and **kwargs.
# def customer_order(customer_name,order_id,status="pending",*details,**info):
#     # positional 
#     print("this is positional argument example:")
#     print(f"{customer_name} your order_id is:{order_id}")

#     # default
#     print("this is default argument example:")
#     print(f"status:{status}")

#     # *args
#     print("this is *args argument example:")
#     for i in details:
#         print(f"{i}")

#     # **info
#     print("this is **kwargs argument example:")
#     for key,value in info.items():
#         print(f"{key}: {value}")


# customer_order("rafiya",101,"recieved","cofee","sandwitch", payment="online", review="5star",feedback="good")

# # 8. Write a function to calculate the average of numbers passed through *args.

# def mark_details(*marks):
#     total=sum(marks)/len(marks)
#     print(f"avg marks is:{total}")

# mark_details(80,90,20,30,40,50,70,12)

# # 9. Create a function that prints student information using keyword arguments.
# def student_marks(name,year,rollno,mark):
#     return f"{name} is {year} rollno is {rollno} and marks are {mark}"

# print(student_marks(name='rafiya',rollno='1',year='4th',mark='95'))
# print(student_marks('reena','3rd','2','90'))  
# print(student_marks(name='sushma',mark='85',rollno='3',year='2nd'))

# # 10. Write a function that combines positional arguments, default arguments, *args, and **kwargs in one program.

# def employe_details(name,location,status="pending",*vaction ,**details):
#     print("positional arguments")
#     print(f"{name},{location}")

#     print("default arguments")
#     print(f"ticket:{status}")

#     print("*args")
#     for i in vaction:
#         print(f"{i} ")

#     print("**kwargs")
#     for key,value in details.items():
#         print(f"{key}={value}")

# employe_details("preethi","hyderabad","booked","charminar","golconda",ticket_price ="2000",vaction ='4days')



# # 1. Write a program to find the minimum, maximum, and sum of a list of numbers.

'''a=[20,60,3,4,8,9,20,33,76,41,33]
print(max(a))
print(min(a))
print(sum(a))

# # # 2. Write a program demonstrating local and global variables.

r=10
def display(r):
    print("this is local variable:",r)
    r=r+2
    print("this is local variable:",r)
    print("this is local variable:",r)
    print("this is local variable:",r*10)
    

display(501)

print("this is global variable:",r)

# 3. Create a dictionary of five subjects with default value 0 using fromkeys().

subjects={"python","html","css","sql","ml"}
subject_dict=dict.fromkeys(subjects,0)
print(subjects)
print(subject_dict)


# # # 4. Combine student names and marks using zip().
names=["rafiya","reena","kavya","begum","srilakshmi"]
marks=[95,99,96,94,92]

c=tuple(zip(names,marks))
print(c)
d=list((zip(names,marks)))
print(d)
e=dict((zip(names,marks)))
print(e)
f=set((zip(names,marks)))
print(f)

# # # 5. Display student names with serial numbers using enumerate().

student=["rafiya","reena","preethi","srilakshmi","rishi","priya"]
for i in range(len(student)):
    print(i,student[i])
b=dict(enumerate(student,start=1))

print(b)
   
# # #    6. Use map() to calculate squares of numbers.


def cal_square(x):
    return x**2

squares=[1,2,3,4,5]
print(list(map(cal_square,squares)))


def cal_square(x):
    return x ** 2

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
squares = list(map(cal_square, numbers))

print(squares)

# # # 7. Use filter() to display only even numbers./
numbers=[1,2,3,4,5,6,7,8,9,10]
def display(x):
    return x%2==0

even_numbers=list(filter(display,numbers))
print(even_numbers)

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
def display(x):
    return x%2==0

even_numbers=list(filter(display,numbers))
print(even_numbers)

# # 8. Accept a list using eval() and display it.

a=input("enter values in list:")
my_a=eval(a)

print("the accept list is:",my_a)
print("type of list is:",type(my_a)) 

# # 9. Write a student result program using min(), max(), and sum().

student_name = "rafiya kowsar"
marks = [85, 92, 78, 64, 89]
subjects = ["Math", "Science", "English", "History", "Computer"]


print(f"Student Name: {student_name}")
print("----------------")

for subject, i in zip(subjects, marks):
    print(f"{subject}: {i}")

total_score = sum(marks)
highest_score = max(marks)
lowest_score = min(marks)
average_score = total_score / len(marks)

print("----------------")

print(f"Total Marks:   {total_score}")
print(f"Highest Mark:  {highest_score}")
print(f"Lowest Mark:   {lowest_score}")
print(f"Average Mark:  {average_score:.2f}")

print("----------------")



# 10. Write a menu-driven program that uses at least four of the above functions.
student_name = "Rafiya Kowsar"
subjects = ["Math", "Science", "English", "History", "Computer"]

raw_marks = [65, 92, 78,90,85]



def is_high_score(score):
    return score >= 75


def display_menu():
    print(f"\n--------------------------")
    print("1. View Total, Highest, & Lowest Marks (uses sum, max, min)")
    print("2. Numbered Subject List (uses enumerate)")
    print("3. View Subject-Mark Pairs (uses zip)")
    print("4. View Only Passing Marks >= 75 (uses filter)")
    print("5. Exit")
    print("-------------------------")


# Main Menu Loop
while True:
    display_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        
        print("\n--- using sum,min,max ---")
        print(f"Total Score:  {sum(raw_marks)}")
        print(f"Top Score:    {max(raw_marks)}")
        print(f"Lowest Score: {min(raw_marks)}")
        break
    elif choice == "2":
        
        print("\n--- enumerate ---")
        for index, subject in enumerate(subjects, start=1):
            print(f"{index}. {subject}")
        break
    elif choice == "3":
       
        print("\n--- zip---")
        for subject, score in zip(subjects, raw_marks):
            print(f"{subject} -{score} marks")
        break
    elif choice == "4":
      
        print("\n------filter ---")
        high_scores = list(filter(is_high_score, raw_marks))
        print(f"Qualifying marks: {high_scores}")
        break

    elif choice == "5":
        print("\nExiting program. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please pick a number from 1 to 5.")
        break;
'''
'''
# 1. Write a lambda function to add two numbers.

x,y=map(int,input("enter two numbers by spaces:").split())
l=lambda x,y:x+y
print(l(x,y))

# 2. Write a lambda function to find the square of a number.
a=int(input())
squares=lambda x:x**2
print(squares(a))

#3. Use map() with lambda to square a list of numbers.
a=list(map(int,input("enter the list of elements").split()))
squares=list(map(lambda x:x**2,a))
print(squares)

# 4. Use filter() to display only even numbers from a list.
a=list(map(int,input("enter the list of elements").split()))
f=list(filter(lambda x:x%2==0,a))
print(f)

# 5. Write a program to find the sum of a list using sum().

a=list(map(int,input("enter the list of elements").split()))
b=sum(map(lambda x:x,a))
print(b)

a=[1,2,3,4,5,6,7]
b=sum(a)
print(b)

# 6. Write a program to find the maximum and minimum values in a list.

a=list(map(int,input("enter the list of elements").split()))
m=max(a,key=lambda x:x)
n=min(a,key=lambda x:x)
print(f"maximum is:{m},minimum is:{n}")

# 7. Use enumerate() to print the index and value of each fruit in a list.

fruits = ["apple", "banana", "cherry", "date"]
b=list(map(lambda x:(x[0],x[1]) ,(enumerate(fruits,start=1))))
print(b)



   
# 8. Write a function using *args to calculate the total marks.
def total_marks(*args):
    total = lambda marks: sum(marks)
    return total(args)

print(total_marks(40,10,20,30,40))

# 9. Write a function using **kwargs to display student details.
def student_details(**kwargs):
    display = lambda details: [print(key, ":", value) for key, value in details.items()]
    display(kwargs)

student_details(Name="Rafiya", Age=22, Course="Python", Marks=95)

# 10. Write a program using if-elif-else to check whether a number is Positive, Negative, or Zero.

result=lambda x:"positive" if x>0 else ("negative" if x<0 else "zero")
a=int(input())
print(result(a))



contacts = []

while True:
    print("\n---- CONTACT BOOK ----")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Update Contact")
    print("4. Show All Contacts")
    print("5. Exit")

    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        name = input("Enter Name: ")
        if not name:
            print("Name should not be blank!")
        else:
            exists = False
            for contact in contacts:
                if contact["name"] == name:
                    exists = True
                    break
            if exists:
                print("Contact already exists!")
            else:
                phone = input("Enter Phone Number: ")
                email = input("Enter Email: ")

                contact = {"name": name,"phone": phone,"email": email}

                contacts.append(contact)
                print("Contact Added Successfully!")

    elif choice == 2:
        name = input("Enter Name to Delete: ")

        for contact in contacts:
            if contact["name"] == name:
                contacts.remove(contact)
                print("Contact Deleted Successfully!")
                break
        else:
            print("Contact Not Found!")

    elif choice == 3:
        name = input("Enter Name to Update: ")
        for contact in contacts:
            if contact["name"] == name:
                contact["phone"] = input("Enter New Phone Number: ")
                contact["email"] = input("Enter New Email: ")
                print("Contact Updated Successfully!")
                break
        else:
            print("Contact Not Found!")

    elif choice == 4:
        if len(contacts) == 0:
            print("No Contacts Available!")
        else:
            print("\n----- CONTACT LIST -----")
            for contact in contacts:
                print("Name :", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("----------------------")

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Enter 1 to 5.")
''''''
# 1. Generate a random integer between 1 and 100.

import random
print(random.randint(1,100))

# 2. Pick a random name from a list.

a=['rafiya','kavya','begum','srilakshmi','varalakshmi']
print(random.choice(a))

a=list(map(str,input("enter a list:").split()))
print(random.choice(a))
# 3. Shuffle a list of 10 numbers.
n=[0,1,2,3,4,5,6,7,8,9,]
random.shuffle(n)
print(n)

a=list(map(int,input("enter a list:").split()))
random.shuffle(a)
print(a)
# 4. Print the calendar for your birth month and
#  year.
import calendar
print(calendar.month(2002,4))

# 5. Check whether the year 2028 is a leap year using calendar module.

import calendar
print(calendar.isleap(2028))

# 7. Write a function using *args to find the sum of numbers.
def display(*p):
    return sum(p)

print(display(3,4,5,6,7,8,9))

# 8. Write a function using **kwargs to display student details.
def display(**p):
    for key,values in p.items():
        print(f"{key}:{values}")

display(name='rafiya',year='1st year',location='hyderabad')

# 9. Use min(), max(), and sum() on a list of marks.
a=list(map(int,input("enter a list:").split()))
print(f"minimum number is:{min(a)}")
print(f"maximum number is:{max(a)}")
print(f"sum sum:{sum(a)}")


# 10. Create a menu-driven program combining random, calendar, and functions.

print("menu driven program")
print("\nrandom\ncalender\nfunction")

choice=int(input("choose a number:(1-4):"))

if choice == 1:
    import random
    print(random.randrange(2,100,2))
elif choice == 2:
    import calendar
    print(calendar.month(2026,3))
elif choice == 3:
    def display(**a):
        for key,value in a.items():
            print(f"{key}={value}")
    display(name="rafiya",age="21",location="hyderabad")
else:
    print("number should be between 1 to 3")
    print("thank you")'''

'''
# 1. Generate a 6-digit OTP using random.randint().

import random
b=random.randint(200000,500000)
print("Otp is :",b)


# 2. Generate a 4-digit OTP using random.choice().
import random
a="0123456789"
otp="".join(random.choice(a) for i in range(4))
print("Otp is :",otp)

# 3. Generate a 6-digit OTP using random.choices().
import random
a="0123456789"
otp="".join(random.choices(a,k=6))
print("Otp is :",otp)

# 4. Display the current date and time using datetime module.
import datetime
print(datetime.datetime.now())

# 5. Display only the current date.
import datetime
print(datetime.date.today())


# 6. Print the calendar of the current month.
import calendar
import datetime
now=datetime.datetime.now()
current_year=now.year
current_month=now.month
print(calendar.month(current_year,current_month))

# 7. Print the calendar of a given year using calendar module.

import calendar
year=int(input("enter the year:"))
print(calendar.calendar(year))


# 8. Generate an OTP and verify it with user input.
import random 
otp=random.randint(1000000,8000000)
print("otp is:",otp)
a=int(input("enter otp:"))
if otp == a:
    print("Otp is valid")
else:
    print("Otp is invalid")

# 9. Generate an OTP and allow only 3 verification attempts.
import random 
otp=random.randint(10000,80000)
print("otp is:",otp)
a=0
while a<3:
    b=int(input("Enter otp:"))
    if b==otp:
        print("Otp is Success")
        break
    a+=1
    print(f"wrong otp ,{a} attempt complted")
   
    if a==3:
        print("Your attempts completed,Invalid Otp")


# 10. Generate an OTP and display the generation time using datetime.

import random
import datetime

otp = random.randint(100000, 999999)

now = datetime.datetime.now()


# Display the results
print(f"OTP is: {otp} Generation Time at:{now}")
'''

#  otp for time duration

''''import random
import time


otp = random.randint(100000, 999999)
duration = 30  
start_time = time.time()

print(f"Your OTP is: {otp}")
print(f"You have {duration} seconds to enter otp")

user_input = input("Enter OTP: ")
input_time = time.time()

time_taken = input_time - start_time

if time_taken > duration:
    print(f"Timed out You to {time_taken} seconds, OTP expired")
elif user_input == str(otp):
    print(f"OTP verified in {time_taken} seconds")
else:
    print("Incorrect OTP.")

'''


# 1. Write a program to create a text file and write your name into it.
# a=open("rafiya.txt","w")
# b=a.write("Iam Rafiya Kowsar Nice to meet u")
# a.close()

# 2. Write a program to read and display the contents of a file.

# a=open("task2.py","r")
# print(a.read())

# 3. Write a program to append a new line to an existing file.

# a=open("task3.txt","a")
# b="welcome to my world"
# a.write(b)
# a.close()
# a=open("task3.txt","r")
# print(a.read())


# 4. Write a program using with open() to read a file.
# a=open("task3.html","r")
# print(a.read())

# 5. Write a program to count the number of lines in a text file.

# a=open("task3.txt","r")
# count=0
# for i in a:
#     count+=1
# print(f"Total count is:{count}")

# 6. Write a program to copy the contents of one text file into another.



# a=open("task5.html","r")
# c=a.read()
# a.close()
# b=open("task5_copy.html","w")
# b.write(c)
# b.close()
# print("File copied successfully")

# 7. Write a program to display the first 5 characters of a file.
# a=open("task3.txt","r")
# print(a.read(5))
# a.close()

# 8. Write a program to demonstrate seek() and tell().

# a=open("rafiya.txt","r")
# print(a.read(10))
# a.seek(0)
# print(a.read(2))
# print(a.tell())
# a.read(10)
# print(a.tell())
# # a.close()

# a=open("rafiya.txt","w")
# a.write("iam in india")

# a=open("rafiya.txt","r")
# print(a.tell())
# print(a.read(8))
# print(a.tell())
# a.seek(0)
# print(a.tell())
# print(a.read())
# print(a.tell())

# 9. Write a program to check whether a file exists before opening it.
# import os
# if os.path.exists("task4.html"):
    
#     file = open("task4.html", "r")
#     print(file.read())
#     file.close()
#     print("file exists")
# else:
#     print("File does not exist!")


# 10. Write a program to read a file line by line using a loop.
# a=open("task3.txt","r")
# for i in a:
#     print(i.strip())



# regex 

# import re
# n=(input("enter the input:"))
# a=re.findall(r"\d+", n)
# print(a)

# 1. Validate a 10-digit Indian Mobile Number Must be 10 digits
# First digit must be 6, 7, 8, or 9
# import re

# phone = input("Enter phone number: ")

# pattern = r"^[6-9]\d{9}$"

# if re.search(pattern, phone):
#     print("Valid Phone Number")
# else:
#     print("Invalid Phone Number")
# At least 8 characters One uppercase One lowercase One digit One special character
# import re

# password = input("Enter Password: ")

# pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'

# if re.match(pattern, password):
#     print("Valid Password")
# else:
#     print("Invalid Password")


# removing extra spaces

# import re
# text = input("enter input()")
# result = re.sub(r'\s+', ' ', text)
# print(result)

# Replace
# import re
# text = "My name is Rafiya and mobile number 9876543210"
# result = re.sub(r'\d', '*', text)
# print(result)

# findall
# import re
# text = "Price is 250 and GST is 18.5%"
# numbers = re.findall(r'\d+\.?\d*', text)
# print(numbers)

# split
# import re
# text = "Apple,Banana,Orange, Mango"
# result = re.split(",", text)
# print(result)


# import re
# text = input("enter the input:")
# result = re.search("am", text)

# if result:
#     print("Found")
# else:
#     print("Not Found")


# Exception handling

# 1. Write a program to safely divide two numbers using exception handling.
'''
try:
    a = int(input("Enter num1: "))
    b = int(input("Enter num2: "))
    result = a / b
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Division by zero is not allowed")
finally:
    print("Program completed")


# 2. Handle ValueError while accepting age from the user.
try:
    age = int(input("Enter your age: "))
    print(f"Your age is: {age}")
except ValueError:
    print("Please enter a valid integer")   

# 3. Read a file and handle FileNotFoundError.

try:
    a = open("tasking3.txt", "r")
    print(a.read())
    a.close()
except FileNotFoundError:
    print("File not found") 
finally:
    print("Program completed")

# 4. Create a calculator using try and except.

try:
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        print("Invalid operator")
    print(f"Result: {result}")
except ZeroDivisionError:

    print("Division by zero is not allowed")
except ValueError:
    print("Please enter valid numbers")
except Exception as e:
    print(f"An error occurred: {e}")

# 5. Demonstrate multiple except blocks.
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Division by zero is not allowed")
except ValueError:
    print("Please enter valid integers")
except Exception as e:
    print(f"An error occurred: {e}")

#



# 6. Use else and finally in a bank transaction example.
try:
    balance = 5000
    amount = float(input("Enter withdrawal amount: "))
    if amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print("Amount withdrawn successfully")

except ValueError:
    print("Error: Please enter a valid amount")
else:
    print("Current Balance =", balance)
finally:
    print("Thank you for using our bank")



# 7. Create a custom exception for insufficient balance.

class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    amount = float(input("Enter withdrawal amount: "))
    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance")
    balance -= amount
    print("Amount Withdrawn Successfully")
    print("Remaining Balance =", balance)

except InsufficientBalanceError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid amount")

except Exception as e:
    print("Error:", e)



# 8. Handle IndexError while accessing list elements.

try:
    a=[99,89,66,44,77,88,90]
    index=int(input("enter the index:"))
    print(a[index])
except IndexError:
    print("Index out of range")
except ValueError:
    print("Please enter a valid integer")



# 9. Handle KeyError while reading dictionary values.
try:
    student = {
        "name": "Rafiya",
        "age": 21,
        "location": "hyderabad",

    }

    key = input("Enter key: ")
    print(student[key])

except KeyError:
    print("Key not found.")

except Exception as e:
    print("Error:", e)

# 10. Build a login program that validates numeric OTP using exception handling.

try:
    import random
    otp = random.randint(100000, 999999)
    print(f"Your OTP is: {otp}")

    user_input = int(input("Enter OTP: "))

    if user_input == otp:
        print("Login Successful")
    else:
        print("Invalid OTP")
except ValueError:
    print("Please enter a valid numeric OTP")
except Exception as e:
    print("An error occurred:", e)
finally:
    print("Thank you")
'''
''''
# 1. Design a log analyzer that reads a large log file line by line and prints the top 5 IP addresses with the highest number of requests without loading the entire file into memory.
# 2. Write a Python program to detect duplicate records in a list of employee dictionaries based on Employee ID.


# employees = [
#     {"id": 101, "name": "Rafiya"},
#     {"id": 102, "name": "Kowsar"},
#     {"id": 101, "name": "Rafiyashaik"},
#     {"id": 103, "name": "Preethi"},
#     {"id": 102, "name": "Kowsarshaik"},
#     {"id": 104, "name": "Srilakshmi"}
# ]

# ids = []

# print("Duplicate Employee Records:")

# for employee in employees:
#     if employee["id"] not in ids:
#         ids.append(employee["id"])
#     else:
#         print(employee)


# 3. Create a function that safely reads a CSV file and handles all possible exceptions while returning valid rows only.

# 4. Implement a simple task scheduler using only Python lists, dictionaries, and functions (no external libraries).


# from fileinput import filename


# tasks = []

# def add_task():
#     name = input("Enter Task Name: ")
#     task = {
#         "Task": name,
#         "Status": "Pending"
#     }
#     tasks.append(task)
#     print("Task Added Successfully!")


# def view_tasks():
#     if len(tasks) == 0:
#         print("No Tasks Available!")
#     else:
#         print("\nTask List:")
#         for i in range(len(tasks)):
#             print(i + 1, tasks[i]["Task"], "-", tasks[i]["Status"])

# def update_task():
#     view_tasks()
#     n = int(input("Enter Task Number to Update: "))
#     new_task = input("Enter New Task Name: ")
#     tasks[n - 1]["Task"] = new_task
#     print("Task Updated Successfully!")


# def complete_task():
#     view_tasks()
#     n = int(input("Enter Task Number to Complete: "))
#     tasks[n - 1]["Status"] = "Completed"
#     print("Task Marked as Completed!")

# # Delete Task
# def delete_task():
#     view_tasks()
#     n = int(input("Enter Task Number to Delete: "))
#     tasks.pop(n - 1)
#     print("Task Deleted Successfully!")


# while True:
#     print("\n----------Task  ----------")
#     print("1. Add Task")
#     print("2. View Tasks")
# #     print("3. Update Task")
# #     print("4. Complete Task")
# #     print("5. Delete Task")
# #     print("6. Exit")

# #     choice = int(input("Enter Your Choice: "))

# #     if choice == 1:
# #         add_task()

# #     elif choice == 2:
# #         view_tasks()

# #     elif choice == 3:
# #         update_task()

# #     elif choice == 4:
# #         complete_task()

# #     elif choice == 5:
# #         delete_task()

# #     elif choice == 6:
# #         print("Thank You!")
# #         break

# #     else:
# #         print("Invalid Choice!")


# # 5. Write a program to process 1 million numbers from a text file and print the second largest unique value using minimum memory.

# def second_largest(filename):
#     largest = None
#     second = None

#     try:
#         file = open(filename, "r")

#         for line in file:
#             num = int(line)

#             if largest is None or num > largest:
#                 second = largest
#                 largest = num

#             elif num != largest and (second is None or num > second):
#                 second = num
           

#         file.close()

#         print("Second Largest Number =", second)
#         print("Largest Number =", largest)

#     except FileNotFoundError:
#         print("File not found.")

#     except Exception as e:
#         print("Error:", e)


# second_largest("numbers.txt")


# 6. Develop a menu-driven banking system supporting account creation, deposit, withdrawal, balance enquiry, and transaction history using file handling.

# def create_account():
#     acc = input("Enter Account Number: ")
#     name = input("Enter Name: ")
#     balance = 0

#     file = open("bank.txt", "a")
#     file.write(acc + "," + name + "," + str(balance) + "\n")
#     file.close()

#     print("Account Created Successfully!")

# def deposit():
#     acc = input("Enter Account Number: ")
#     amount = int(input("Enter Deposit Amount: "))

#     file = open("bank.txt", "r")
#     data = file.readlines()
#     file.close()

#     file = open("bank.txt", "w")

#     for line in data:
#         record = line.strip().split(",")

#         if record[0] == acc:
#             record[2] = str(int(record[2]) + amount)

#         file.write(",".join(record) + "\n")

#     file.close()
#     print("Amount Deposited Successfully!")

# def withdraw():
#     acc = input("Enter Account Number: ")
#     amount = int(input("Enter Withdraw Amount: "))

#     file = open("bank.txt", "r")
#     data = file.readlines()
#     file.close()

#     file = open("bank.txt", "w")

#     for line in data:
#         record = line.strip().split(",")

#         if record[0] == acc:
#             if int(record[2]) >= amount:
#                 record[2] = str(int(record[2]) - amount)
#             else:
#                 print("Insufficient Balance")

#         file.write(",".join(record) + "\n")

#     file.close()

# def balance():
#     acc = input("Enter Account Number: ")

#     file = open("bank.txt", "r")

#     for line in file:
#         record = line.strip().split(",")

#         if record[0] == acc:
#             print("Balance =", record[2])

#     file.close()

# def history():
#     file = open("bank.txt", "r")

#     print("\nAccount Details")
#     for line in file:
#         print(line.strip())

#     file.close()

# while True:
#     print("\n----- BANK MENU -----")
#     print("1. Create Account")
#     print("2. Deposit")
#     print("3. Withdraw")
#     print("4. Balance Enquiry")
#     print("5. Transaction History")
#     print("6. Exit")

#     choice = int(input("Enter Choice: "))

#     if choice == 1:
# #         create_account()

# #     elif choice == 2:
# #         deposit()

# #     elif choice == 3:
# #         withdraw()

# #     elif choice == 4:
# #         balance()

# #     elif choice == 5:
# #         history()

# #     elif choice == 6:
# #         print("Thank You!")
# #         break

# #     else:
# #         print("Invalid Choice")


# # 7. Implement a student result processing system that calculates ranks while handling ties correctly.


# students = {
#     "Rafiya": 90,
#     "Kowsar": 85,
#     "Preethi": 90,
#     "Srilakshmi": 80,
#     "Anusha": 75
# }


# sorted_students = sorted(students.items(), key=lambda x: x[1], reverse=True)

# rank = 1
# previous_marks = None

# print("Name Marks Rank")

# for i in range(len(sorted_students)):
#     name = sorted_students[i][0]
#     marks = sorted_students[i][1]

#     if marks != previous_marks:
#         rank = i + 1

#     print(name, marks, rank)

#     previous_marks = marks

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
check_password(password)'''




