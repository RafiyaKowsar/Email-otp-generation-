'''
a="Programming"
print(a[0])
print(a[-1])
print(a[5])


b='Artificial Intelligence'
print(b[::3])

c='OpenAI'
print(c[::-1])

d='python fullstack' 
print(d.title())
print(d.upper())

e='banana papaya'
print(e.count(a))




student_marks = {"rafiya": 85,"reena": 92,"sushma": 78, "meena": 95,"tina": 88}

print(student_marks.keys())
print(student_marks.values())

employee_details={"name":"rafiya","salary":30000}
print(employee_details)
employee_details["salary"]=50000
print(employee_details)
employee_details["department"]="Tech"
print(employee_details)


a={"ap":"vizag","telangana":"hyderabad","tamilnadu":"chennai"}
b=a.pop("telangana")
print(a)


a={'course':'FullStackPython'} 
b=a['course'][::2]

print(b)
'''
'''
# sets
s = 'Python'
print(s[1:5:2] )

print(s[::2])
# 1
a=input("enter your name:")
print("Hello",a,"!Welcome to Python")
# 2
age=int(input("enter age:"))
print("My age after 5 years:", age+5)
# 3
n1=int(input("enter the n1:"))
n2=int(input("enter the n2:"))
print("Sum of two nums:", n1+n2)
# 4
n1=int(input("enter the n1:"))
n2=int(input("enter the n2:"))
print("Addition of two nums:", n1+n2)
print("Subtraction of two nums:",n1-n2)
print("multiplication of two nums:",n1*n2)
print("division of two nums:",n1/n2)
# 5
l=int(input("enter the length:"))
b=int(input("enter the breadth:"))
area=l*b
print("Area of a Rectangle: ",area)

# 6
l=int(input("enter the length:"))
b=int(input("enter the breadth:"))
perimeter=2*(l+b)
print("The perimeter of the rectangle is:",perimeter)

# 7
radius = int(input("Enter radius: "))
pi=3.14
diameter = 2 * radius
circumference = 2 * pi * radius

print("Diameter:",diameter)
print("Circumference:",circumference)
# 8
sub1 = int(input("Enter marks for Subject 1: "))
sub2 = int(input("Enter marks for Subject 2: "))
sub3 = int(input("Enter marks for Subject 3: "))


total = sub1 + sub2 + sub3
average = total / 3

print("Total Marks:",total)
print("Average is:",average)

# 9
name = input("Enter employee name: ")
monthly_salary = int(input("Enter monthly salary: "))

annual_salary = monthly_salary * 12

print("Employee Name: " ,name)
print("Annual Salary: " ,annual_salary)

# 10
product = input("Enter product name: ")
price = int(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total_bill = price * quantity

print("Product: " , product)
print("Total Bill: ",total_bill)
'''

'''# conditions
n=int(input("enter the num:"))
if n>0:
    print("Positive num")
elif n<0:
    print("Negative num")
else:
    print("zero")

age=int(input("enter age:"))
if age>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")

n1=int(input("enter the num1:"))
n2=int(input("enter the num2:"))
if n1>n2:
    print("n1 is largest num")
else:
    print("n2 is largest num")


n1=int(input("enter the num1:"))
n2=int(input("enter the num2:"))
n3=int(input("enter the num2:"))

if n1>n2 and n1>n3:
    print("n1 is largest num")
elif n2>n3 and n2>n1:
    print("n2 is largest num")
else:
    print("n3 is largest num")
    
n=int(input("enter the num:"))
if n%2==0:
    print('even')
else:
    print('odd')

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")


year=int(input("enter year:"))
if (year%4==0 and year%100!=0) or year%400==0:
    print("leaf year")
else:
    print("not a leaf year")


username=(input("enter username:"))
password=int(input("eneter password:"))
if username=='rafiya' and password==1234:
    print("Login successful")
else:
    print("invalid Credentials")

char = input("Enter a character: ")

if char in ('a', 'e', 'i', 'o', 'u','A','E','I','O','U'):
    print("Vowel")
else:
    print("Consonant")


salary = float(input("Enter your monthly salary: "))

if salary >= 30000:
    print("You are eligible for the loan.")
else:
    print("You are not eligible for the loan.")
'''

# loops
# 1
# a=1
# while a<=20:
#     print(a,end=" ")
#     a+=1

# print("\n")
# # 2
# for i in range(2,20,2):
#     print(i,end=" ")
# print("\n")

# # 3
# a= 'Programming'
# for i in a:
#     print(i)

# # 4
# for i in range(10,0,-1):
#     print(i,end=" ")
# 5
# n=7
# for i in range(1,11):
#     print(f"{n} * {i} = {n* i}")

# # 6
# a=1
# sum=0
# while a<=100:
#     sum+=a
#     a+=1
# print("sum of nums from 1 to 100 is:",sum)

# # 7
# for n in range(1,31):
#     if n%2==0:
#         continue
#     print(n,end=" ")

# # 8
# nums = [10, 15, 20, 25, 30]

# for num in nums:
#     if num == 25:
#         print("Found the num :",num)
#         break  

# a='123456789'



# marks=int(input())
# if(marks>=90):
#     print("grade A")
# elif(marks>=80):
#     print("grade B")
# elif(marks>=70):
#     print("grade c")
# elif(marks>=60):
#     print("grade D")
# elif(marks>=50):
#     print("grade E")
# elif(marks>=0):
#     print("fail")
# else:
#     print(" please enter a valid num")


# marks = int(input("Enter marks: "))

# if marks in range(90, 101): 
#     print("Grade A")
# elif marks in range(80, 90):
#     print("Grade B")
# elif marks in range(70, 80): 
#     print("Grade C")
# elif marks in range(60, 70): 
#     print("Grade D")
# elif marks in range(50, 60): 
#     print("Grade E")
# elif marks in range(0, 50):   
#     print("Fail")
# else:
#     print("Please enter a valid num ")
# 

'''# 4. Write a program to check whether a string is a palindrome.
str=(input("enter input"))
if str==str[::-1]:
    print(f"{str} is a palindrome num")
else:
    print(f"{str}not a palindrome num")


# 3. Write a program to check whether a num is a palindrome.
num=int(input("enter the input:"))
temp=num
rev=0
while temp>0:
    digit=temp%10 
    rev=rev*10+digit
    temp=temp//10

if num==rev:
    print("palindrome num")
else:
    print("not a palindrome num")

# 5 Write a program to print the first N Fibonacci nums.
n=int(input("enter the num:"))
if n<1:
    print("please enter valid num")
else:
    a,b=0,1
    for i in range(n):
        print(a ,end=" ")
        a,b=b,a+b

# 6. Write a program to print Fibonacci nums less than 100.

a,b=0,1
while a<100:
        print(a ,end=" ")
        a,b=b,a+b

# 7. Write a program to find the sum of the first N Fibonacci nums.
n=int(input("enter the num:"))
total_sum=0
a,b=0,1

for i in range(n):
    total_sum += a
    a,b=b,a+b

print(f"sum is:{total_sum}")

# 1. Write a Python program to check whether a num is an Armstrong num.
# model1
num=int(input("enter input"))
num_str=str(num)
power = len((num_str))

total = 0
   
for digit in num_str:
    total = total + (int(digit) ** power)
    
if total == num:
    print(f"{num} is a amstrong num")
else:
    print(f"{num} not amstrong num")

num=int(input("enter the input:"))
temp=num
digit_sum=0

num_digit=len(str(num))

while temp>0:
    digit=temp%10 
    digit_sum+=digit**num_digit
    temp=temp//10

if num==digit_sum:
    print("amstrong num")
else:
    print("not a amstrong num")

# 2. Write a program to print all Armstrong nums from 1 to 1000.


for num in range(1, 1001):
    num_str = str(num)
    power = len(num_str)
    
    total = 0
   
    for digit in num_str:
        total = total + (int(digit) ** power)
    
    if total == num:
        print(num, end=" ")

#8. Write a menu-driven program to perform Armstrong, Palindrome, or Fibonacci operations.
print("welcome to menu\n")
print("amstrong num,palindrome num, fibnocci series")
choice=input("enter a choice(1-4)")
if choice=='1':
    num=int(input("enter the num"))
    num_str=str(num)
    power=len(num_str)

    total=0
    for digit in num_str:
        total+=int(digit)** power
    
    if total == num:
        print(f"{num} is a amstrong num")
    else:
        print(f"{num} not amstrong num")   


elif choice=='2':
    num=int(input("enter the num"))
    num_str=str(num)
    if num_str==num_str[::-1]:
        print(f"{num } is a palindrome num")
    else:
        print(f"{num } is not a palindrome num")

elif choice=='3':
    n=int(input("enter the num:"))
    if n<1:
        print("please enter valid num")
    else:
        a,b=0,1
        for i in range(n):
            print(a ,end=" ")
            a,b=b,a+b

elif choice=='4':
    print("exit the program bye")
else:
    print("please enter valid num")

# 9. Accept a num from the user and display whether it is Armstrong, Palindrome, both, or neither.
num = int(input("Enter a num: "))
num_str = str(num)


power = len(num_str)
armstrong_total = 0
for digit in num_str:
    armstrong_total += int(digit) ** power

a = (armstrong_total == num)

b = (num_str == num_str[::-1])

if a and b:
    print(f"{num} is BOTH an Armstrong and a Palindrome num.")
elif a:
    print(f"{num} is an Armstrong num, but NOT a Palindrome.")
elif b:
    print(f"{num} is a Palindrome num, but NOT an Armstrong.")
else:
    print(f"{num} is NEITHER an Armstrong nor a Palindrome num.")

# 10. Write a program to count Armstrong nums between two user-given limits.
lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))

armstrong_count = 0
found_nums = []

for num in range(lower, upper + 1):
    num_str = str(num)
    power = len(num_str)
    total = 0

    for digit in num_str:
        total += int(digit) ** power

    if total == num:
        armstrong_count += 1
        found_nums.append(num)

# Display the results
print("Armstrong nums are:", found_nums)
print("Total Armstrong nums:", armstrong_count)'''



# 1. Write a function to find the largest of three nums.
def largest_three(a,b,c):
    if a>b and a>c:
        return "a is largest"
    elif b>c and b>a:
        return "b is largest"
    else:
        return "c is largest"
a=int(input("enter a value:"))
b=int(input("enter a value:"))
c=int(input("enter a value:"))
    


print(largest_three(a,b,c))

# 2. Write a function to check whether a num is even or odd.

def check(a):
    if a%2==0:
        return "Even"
    else:
        return "Odd"

a=int(input("enter a value:"))
b=int(input("enter a value:"))
print(check(a))

def check_fact(n):
    if n<0:
        return "fact is 0"
    elif n==1:
        return "fact is 1"
    else:
        fact=1
        for i in range(1,n+1):
            fact=fact*i
        return fact
n = int(input("enter integer: "))
print("the factorial is:",check_fact(n))

# 4. Write a function to check whether a year is a leap year.
def leap_check(year):
    if (year%4==0 and year%100!=0) or(year%400==0):
        return "this is leap year"
    else:
        return "this not a leap year"

year=int(input("enter a num:"))
print(leap_check(year))

# 5.Write a function to count vowels in a string.

def count_vowels(text):
    vowels = "aeiou"
    count = 0

    for ch in text:
        if ch in vowels:
            count += 1

    return count


text = input("Enter a string: ").lower()
print("num of vowels:", count_vowels(text))

# 6. Write a function to reverse a num.
def reverse_num(num):
    return int(str(num)[::-1])

num = int(input("Enter a num: "))
print("Reversed num:", reverse_num(num))

# 7. Function to Check Whether a num is Prime

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num+1):
        if num % i == 0:
            return False

        return True
    return False


num = int(input("Enter a num: "))

if is_prime(num):
    print(num, "is a Prime num")
else:
    print(num, "is Not a Prime num")


# 8. Function to Calculate the Sum of First N Natural nums
def sum_natural(n):
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


n = int(input("Enter N: "))
print("Sum =", sum_natural(n))


# 9. Function to Find Maximum Element in a List
def find_max(lst):
    maximum = lst[0]

    for i in lst:
        if i > maximum:
            maximum = i

    return maximum


last = list(map(int, input("Enter nums: ").split()))

print("Maximum element:", find_max(last))


# 10. Function to Count Digits in a num

def count_digits(num):
    count = 0

    while num > 0: 
        count += 1
        num =num // 10

    return count


num = int(input("Enter a number: "))
print("num of digits:", count_digits(num))


# 11. Function to Display Multiplication Table
def multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} * {i} = {num * i}")


num = int(input("Enter a num: "))
multiplication_table(num)


# 12. Function Using yield to Generate Even nums
def even_nums(y):
    for i in range(2, y + 1, 2):
        yield i


n = int(input("Enter limit: "))

for num in even_nums(n):
    print(num, end=" ")


# 13. Function to Check Whether a String is a Palindrome
def is_palindrome(text):
    if text == text[::-1]:
        return True
    else:
        return False


string = input("Enter a string: ")

if is_palindrome(string):
    print("Palindrome")
else:
    print("Not a Palindrome")


# 14. Function to Extract a Substring Using Slicing
def extract_substring(text, start, end):
    return text[start:end]


string = input("Enter a string: ")
start = int(input("Enter start index: "))
end = int(input("Enter end index: "))

print("Substring:", extract_substring(string, start, end))


# 15. Menu-Driven Program Using Functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not possible."
    return a / b


while True:
    print("\n MENU is")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    

    if choice in [1, 2, 3, 4]:
        num1 = float(input("Enter first num: "))
        num2 = float(input("Enter second num: "))

        if choice == 1:
            print("Result =", add(num1, num2))
        elif choice == 2:
            print("Result =", subtract(num1, num2))
        elif choice == 3:
            print("Result =", multiply(num1, num2))
        elif choice == 4:
            print("Result =", divide(num1, num2))
    else:
        print("Invalid Choice")
        break
  
    if choice == 5:
        print("Program Ended")
        break

# # def check(**a):
# #     for i in a.items():
# #         print(i)
# # check()
# # data={"idos":[10,20,30],"nqmes":["rafiya","reena","priya"]}
# # check(**data)

# def marks(*subjects):
#     total=0
#     for mark in subjects:
#         total+=mark
#     print("total marks:",total)
# ar
