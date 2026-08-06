# 1. Find the third largest unique number from a text file without storing all values.
# top=[]
# def third_largest(filename):

#     a=open(filename,"r")
#     for line in a:
#         num = int(line)
#         if num in top:
#             continue
#         top.append(num)
#         top.sort(reverse=True)

#         if len(top)>3:
#             top.pop()
        

#     if len(top) < 3:
#         print("Less than 3 unique numbers.")
#     else:
#         print("Third largest unique number:", top[2])
#     a.close()
# third_largest("numbers.txt")


# 2. Count vowels, consonants, digits, spaces and special characters using a function
# def check_counting(text):
#     vowels = consonants = digits = spaces = special = 0

#     for ch in text:
#         if ch.lower() in "aeiou":
#             vowels += 1
#         elif ch.isalpha():
#             consonants += 1
#         elif ch.isdigit():
#             digits += 1
#         elif ch.isspace():
#             spaces += 1
#         else:
#             special += 1

#     print("Vowels:", vowels)
#     print("Consonants:", consonants)
#     print("Digits:", digits)
#     print("Spaces:", spaces)
#     print("Special Characters:", special)

# text = input("Enter a string: ")
# check_counting(text)

# 3. Merge two sorted lists without using sort().

# def merge_sorted(list1, list2):
#     result = []
#     i = 0
#     j = 0

#     while i < len(list1) and j < len(list2):
#         if list1[i] < list2[j]:
#             result.append(list1[i])
#             i += 1
#         else:
#             result.append(list2[j])
#             j += 1

#     while i < len(list1):
#         result.append(list1[i])
#         i += 1

#     while j < len(list2):
#         result.append(list2[j])
#         j += 1

#     return result

# list1 = [1, 3, 5, 7]
# list2 = [2, 4, 6, 8]

# print("Merged List:", merge_sorted(list1, list2))


# 4. Find the first non-repeating character in a string.

# def non_repeating(a):
#     for ch in a:
#         if a.count(ch) == 1:
#             print("non repeating character in a string:",ch)
#             return
#     print("NO non repeating character in a string")

# a = input("Enter a string: ")
# non_repeating(a)


# 5. Remove duplicate words from a sentence preserving order.

# def remove_duplicates(s):
#     words = s.split()
#     result = []

#     for word in words:
#         if word not in result:
#             result.append(word)

#     print("Sentence after removing duplicates:")
#     print(" ".join(result))


# s = input("Enter a sentence: ")
# remove_duplicates(s)


# 6. Count word frequency from a text file.
# def character_frequency(text):
#     result = {}

#     for ch in text:
#         if ch in result:
#             result[ch] += 1
#         else:
#             result[ch] = 1

#     print("Character Frequency:")
#     for ch in result:
#         print(ch, ":", result[ch])

# text = input("Enter the text: ")
# character_frequency(text)

# 7. Check whether two strings are anagrams without sorting.

# str1 = input("Enter first string: ")
# str2 = input("Enter second string: ")

# if len(str1) != len(str2):
#     print("Not Anagrams")
# else:
#     f = True

#     for ch in str1:
#         if str1.count(ch) != str2.count(ch):
#             f = False
#             break

#     if f:
#         print("Anagrams")
#     else:
#         print("Not Anagrams")


# 8. Find the longest word in a file and its occurrence count.
# def longest_word(filename):
#     file = open(filename, "r")
#     text = file.read()
#     file.close()

#     words = text.split()

#     longest = words[0]

#     for word in words:
#         if len(word) > len(longest):
#             longest = word

#     count = words.count(longest)

#     print("Longest Word:", longest)
#     print("Occurrence Count:", count)

# longest_word("rafiya.txt")



# 9. Validate an Indian mobile number using conditions and string methods.
def check_mobile(number):
    if len(number) == 10 and number.isdigit() and number.startswith(("6", "7", "8", "9")):
        print("Valid Mobile Number")
    else:
        print("Invalid Mobile Number")

number = input("Enter mobile number: ").strip()
check_mobile(number)


# 10. Build a menu-driven calculator using functions.

# def add(a, b):
#     return a + b

# def sub(a, b):
#     return a - b

# def mul(a, b):
#     return a * b

# def div(a, b):
#     return a / b

# while True:
#     print("\n1.Add")
#     print("2.Subtract")
#     print("3.Multiply")
#     print("4.Divide")
#     print("5.Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 5:
#         print("Calculator Closed")
#         break

#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     if choice == 1:
#         print("Result =", add(a, b))
#     elif choice == 2:
#         print("Result =", sub(a, b))
#     elif choice == 3:
#         print("Result =", mul(a, b))
#     elif choice == 4:
#         if b != 0:
#             print("Result =", div(a, b))
#         else:
#             print("Cannot divide by zero")
#     else:
#         print("Invalid Choice")