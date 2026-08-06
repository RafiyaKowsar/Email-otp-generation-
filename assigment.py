# 1.	Write a Python program to create a Student Management System using functions. 
# The program should allow users to add, search, update, delete, and display student records. 

# students=[]

# def adding():
#     print("----Student Adding----")
#     Roll=input("enter the student RollNo:")
    
    
#     for student in students:
#         if student["RollNo"]==Roll:
#             print("RollNo already exists")
#             print("-----------------------------")
#             return

#     name=input("enter the name:") 
#     gmail=input("enter the gmail:")
#     course=input("enter the course:") 
#     location=input("enter the location:")
#     student={"RollNo":Roll,"name":name,"gmail":gmail,"course":course,"location":location}
#     students.append(student)

#     print("Student Added Successfully!")
#     print("-----------------------------")

# def searching():
#     print("----Student Searching----")
#     Roll=input("enter the student RollNo:")
#     for student in students:
#         if student["RollNo"] == Roll:
#             print("\nStudent Found")
#             print("-----------------------------")
#             print(student)
#             print("-----------------------------")
#             return
    
#     print("Student Not Foound")

# def updating():
#     print("----Student Updating----")
#     Roll=input("enter the student RollNo:")
#     for student in students:
#         if student["RollNo"] == Roll:
#             student["name"] = input("Enter New Name: ")
#             student["course"] = input("Enter New Course: ")
#             student["location"]=input("Enter the Location:")
#             print("Student Updated Successfully!")
#             print("-----------------------------")
#             print(student)
#             print("-----------------------------")
#             return
            

#     print("Student Not Found")

# def deleting():
#     print("----Student Deleting----")
#     roll = input("Enter Roll Number to Delete: ")

#     for student in students:
#         if student["RollNo"] == roll:
#             students.remove(student)
#             print("Student Deleted Successfully!")
#             print("-----------------------------")
#             return
 
#     print("Student Not Found")

# def display_students():
#     if len(students) == 0:
#         print("No Student Records Found!")
#     else:
#         print("------ Student Records ------")
#         for student in students:
#             print("RollNo :", student["RollNo"])
#             print("name    :", student["name"])
#             print("course  :", student["course"])
#             print("location:",student["location"])
#             print("-----------------------------")

# while True:
#     print("-----------------------------")
#     print("Student Management System\nadd\nsearch\nupdate\ndelete")
#     print("-----------------------------")
#     choice=int(input("enetr the choice (1-5):"))

#     if choice == 1:
#         adding()
#     elif choice == 2:
#         searching()
#     elif choice == 3:
#         updating()
#     elif choice == 4:
#         deleting()
#     elif choice==5:
#         display_students()
#     elif choice == 6:
#         print("thank you exit")
#         break
#     else:
#         print("Invalid Choice")

# 2.	Write a Python program to generate a 6-digit OTP using the random module and verify the OTP entered by the user. 
# import random 
# otp=random.randint(100000,800000)
# print("otp is:",otp)
# a=int(input("enter otp:"))
# if otp == a:
#     print("Otp is valid")
# else:
#     print("Otp is invalid")

# 3.Create a program to calculate an employee's monthly salary, including HRA, DA, PF deduction, and net salary. 


# basicsalary = float(input("Enter Basic Salary: "))

# hra = basicsalary * 0.20     
# da = basicsalary * 0.10      


# pf = basicsalary * 0.12      


# grosssalary = basicsalary + hra + da
# netsalary = grosssalary - pf

# # Display Results
# print("\n----- Salary Details -----")
# print("Basic Salary   :", basicsalary)
# print("HRA (20%)      :", hra)
# print("DA (10%)       :", da)
# print("PF (12%)       :", pf)
# print("Gross Salary   :", grosssalary)
# print("Net Salary     :", netsalary)

# 4.Write a Python program to count the number of vowels, consonants, digits, spaces, and special characters in a given string. 

# text = input("Enter a string: ")

# vowels = 0
# consonants = 0
# digits = 0
# spaces = 0
# special = 0

# for i in text:
#     if i.lower() in "aeiou":
#         vowels += 1
#     elif i.isalpha():
#         consonants += 1
#     elif i.isdigit():
#         digits += 1
#     elif i.isspace():
#         spaces += 1
#     else:
#         special += 1

# print("Vowels:", vowels)
# print("Consonants:", consonants)
# print("Digits:", digits)
# print("Spaces:", spaces)
# print("Special Characters:", special)

# 5.	Create a program that stores 10 student marks in a list and displays the highest mark, lowest mark, average, total, and grade. 

# marks = list(map(int, input("Enter marks of 10 students separated by space: ").split()))
# highest = max(marks)
# lowest = min(marks)
# total = sum(marks)
# average = total / len(marks)

# # Grade based on average
# if average >= 90:
#     grade = "A+"
# elif average >= 80:
#     grade = "A"
# elif average >= 70:
#     grade = "B"
# elif average >= 60:
#     grade = "C"
# elif average >= 50:
#     grade = "D"
# else:
#     grade = "F"

# print("Marks         :", marks)
# print("Highest Mark  :", highest)
# print("Lowest Mark   :", lowest)
# print("Total Marks   :", total)
# print("Average Marks :", average)
# print("Grade         :", grade)


# 6.Write a Python program to create a bank account menu with Deposit, Withdraw, Balance Enquiry, and Exit options using functions. 

# balance=0

# def deposit():
#     global balance
#     amount=int(input("enter the amount to deposit:"))
#     balance=+amount
#     print("Amount Deposit Successfully")


# def withdraw():

#     global balance
#     amount=int(input("enter the amount to deposit:"))
#     if amount<=balance:
#         balance -= amount
#         print("Amount Withdrawn Successfully")
#     else:
#         print("Insufficient Balance")

# def balanceenquiry():
#     print("Current Balance:",balance)

# while True:
#     print("\n----- BANK MENU -----")
#     print("1. Deposit\n2. Withdraw\n3. Balance Enquiry\n4. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         deposit()
#     elif choice == 2:
#         withdraw()
#     elif choice == 3:
#         balanceenquiry()
#     elif choice == 4:
#         print("Thank You")
#         break
#     else:
#         print("Invalid Choice  Please try again.")   


# 7.	Write a Python program to check whether a given string is a palindrome without using slicing ([::-1]). 
# text = input("Enter a string: ")

# a = True

# for i in range(len(text) // 2):
#     if text[i] != text[len(text) - 1 - i]:
#         a = False
#         break

# if a:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# 8.	Create a Python program to display the current date and time using the datetime module and calculate the number of days remaining until the New Year. 
# import datetime

# current=datetime.datetime.now()

# new_year=datetime.datetime(current.year+1,1,1)
# remaining_days=(new_year-current).days

# print("Current Date and Time:", current)
# print("New Year:", new_year)
# print("Days Remaining Until New Year:", remaining_days)


# 9.	Write a Python program to print the calendar of any month and year entered by the user using the calendar module. 

# import calendar
# year=int(input("Enter the year:"))
# month=int(input("enter the month(1-12):"))
# print(calendar.month(year,month))


# 10.	Write a Python program to create a login system that allows only three attempts to enter the correct username and password
# # Correct username and password

# username = "admin"
# password = "1234"

# attempts = 3

# while attempts > 0:
#     user = input("Enter Username: ")
#     pwd = input("Enter Password: ")

#     if user == username and pwd == password:
#         print("Login Successful")
#         break
#     else:
#         attempts -= 1
#         print("Invalid Username or Password.")
#         print("Attempts Left:", attempts)

# if attempts == 0:
#     print("Too many failed attempts.")


# 11.	Write a Python program to remove duplicate elements from a list while maintaining the original order. 

# fruits = input("Enter fruit names separated by space: ").split()

# d = []

# for fruit in fruits:
#     if fruit not in d:
#         d.append(fruit)
# print("List original order:",fruits)
# print("List After Removing Duplicates:", d)

# # 12.	Create a Python program that stores employee details in a dictionary and allows searching for an employee using the employee ID. 

# employees = {
#     101: {"Name": "Rafiya", "Department": "HR", "Salary": 30000},
#     102: {"Name": "Priya", "Department": "IT", "Salary": 45000},
#     103: {"Name": "Reena", "Department": "Finance", "Salary": 40000},
#     104: {"Name": "begum", "Department": "Sales", "Salary": 35000}
# }

# emp_id = int(input("Enter Employee ID: "))

# if emp_id in employees:
#     print("---Employee Details---")
#     print("ID        :", emp_id)
#     print("Name      :", employees[emp_id]["Name"])
#     print("Department:", employees[emp_id]["Department"])
#     print("Salary    :", employees[emp_id]["Salary"])
# else:
#     print("Employee ID Not Found!")



# 13.	Write a Python program to calculate the frequency of each character in a string without using built-in counting functions. 
# text = input("Enter a string: ")

# frequency = {}

# for a in text:
#     if a in frequency:
#         frequency[a] += 1
#     else:
#         frequency[a] = 1

# print("\naaracter Frequencies:")
# for a in frequency:
#     print(a, ":", frequency[a])

# 14.	Create a Python program that accepts 10 product prices and displays the total bill, GST amount (18%), discount (10%), and final payable amount.
 
# prices = []

# print("Enter the prices of 10 products:")

# for i in range(10):
#     price = float(input(f"Product {i+1} Price: "))
#     prices.append(price)


# total = sum(prices)

# gst = total * 0.18
# discount = total * 0.10

# final_amount = total + gst - discount

# print("\n----- BILL -----")
# print("Total Bill      :", total)
# print("GST (18%)       :", gst)
# print("Discount (10%)  :", discount)
# print("Final Amount    :", final_amount)

# 15.	Write a Python program to create a simple library management system that allows users to issue books, return books, and display available books using lists. 

# books = ["Python", "Java", "C", "HTML", "SQL"]

# while True:
#     print("\n----- LIBRARY MENU -----")
#     print("1. Display Books\n2. Issue Book\n3. Return Book\n4. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         print("\nAvailable Books:")
#         for book in books:
#             print(book)

#     elif choice == 2:
#         book = input("Enter book name to issue: ")

#         if book in books:
#             books.remove(book)
#             print(book, "issued successfully.")
#         else:
#             print("Book not available.")

#     elif choice == 3:
#         book = input("Enter book name to return: ")

#         if book not in books:
#             books.append(book)
#             print(book, "returned successfully.")
#         else:
#             print("Book already exists in the library.")

#     elif choice == 4:
#         print("Thank You Visit Again.")
#         break

#     else:
#         print("Invalid Choice")

# 17.	Create a Python program using lambda(), map(), and filter() to: 
# •	Convert temperatures from Celsius to Fahrenheit. 
# •	Display only temperatures greater than 30°C. 
# •	Find the highest and lowest temperatures

# celsius = [25, 32, 18, 40]

# fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
 
# above_30 = list(filter(lambda c: c > 30, celsius))

# highest = max(celsius)
# lowest = min(celsius)

# # Display Results
# print("Celsius Temperatures :", celsius)
# print("Fahrenheit Temperatures :", fahrenheit)
# print("Temperatures > 30°C :", above_30)
# print("Highest Temperature :", highest)
# print("Lowest Temperature :", lowest)


# 18.	Write a Python program that generates 10 random numbers between 1 and 100, stores them in a list, and displays: 
# •	Even numbers 
# •	Odd numbers 
# •	Maximum number 
# •	Minimum number 
# •	Average value 



# import random
# numbers = []
# for i in range(10):
#     numbers.append(random.randint(1, 100))


# even = []
# odd = []

# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)


# maximum = max(numbers)
# minimum = min(numbers)
# average = sum(numbers) / len(numbers)

# print("Random Numbers :", numbers)
# print("Even Numbers   :", even)
# print("Odd Numbers    :", odd)
# print("Maximum Number :", maximum)
# print("Minimum Number :", minimum)
# print("Average Value  :", average)



# 20.	Create a Restaurant Billing System using Python. The program should: 
# •	Display a menu with food items and prices. 
# •	Accept multiple customer orders. 
# •	Calculate subtotal, GST, and discount. 
# •	Display the final bill. 
# •	Ask whether the customer wants to place another order.


# menu = { "Dosa": 50, "Idly": 30, "Puri": 60, "Vada": 80, "Coffee": 50,"Tea":40,"water":20}

# while True:
#     print("\n----- RESTAURANT MENU -----")
#     for item, price in menu.items():
#         print(item, "-", price)

#     subtotal = 0
#     while True:
#         item = input("\nEnter food item or (done): ").lower()

#         if item.lower() == "done":
#             break

#         if item in menu:
#             qty = int(input("Enter quantity: "))
#             subtotal += menu[item] * qty
#         else:
#             print("Item not available!")

#     gst = subtotal * 0.18
#     discount = subtotal * 0.10
#     total = subtotal + gst - discount

#     print("\n----- FINAL BILL -----")
#     print("Subtotal      :", subtotal)
#     print("GST (18%)     :", gst)
#     print("Discount(10%) :", discount)
#     print("Payable Amount:", total)

#     choice = input("\nDo you want to place another order? (yes/no): ")

#     if choice.lower() != "yes":
#         print("Thank You Visit Again.")
#         break


# 19.	Write a Python program using file handling to store student details (Roll Number, Name, Course, Marks) in a text file and display all records. 
# a = open("student.txt","w")
# n=int(input("enter number of students:"))

# for i in range(n):
#     roll = input("Enter Roll Number: ")
#     name = input("Enter Name: ")
#     course = input("Enter Course: ")
#     marks = input("Enter Marks: ")

#     a.write(roll + "," + name + "," + course + "," + marks + "\n")

# a.close()
# a = open("student.txt","r")
# print("------------------------")
# print("Roll no     :",roll)
# print("Name        :",name)
# print("Course      :", course)
# print("Marks       :", marks)
# print("------------------------")
# a.close()