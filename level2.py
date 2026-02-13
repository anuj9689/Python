#Write a program to check whether a number is prime.

# num = int(input("Enter the Number:"))
# if num <= 1:
#     print("Not a prime number")
# else:
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             print("Not a prime Number")
#             break
#     else:
#         print("prime number")

# Write a program to find the factorial using:
# for loop
# function
#using loop

# num = int(input("Enter the Number:"))
# fact = 1
# for i in range(1,num + 1):
#     fact = fact * i
#     print("Factorial =", fact)

#Factorial using function


# def factorial(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact = fact * i
#     return fact

# num = int(input("Enter a number: "))
# print("Factorial =", factorial(num))

#Print Fibonacci series up to N terms.
# n = int(input("Enter the  number:"))
# a, b = 0, 1
# for i in range(n):
#     print(a, end= " ")
#     a, b = b,  a + b

# Armstrong Number

#Check whether a number is an Armstrong number.
#Example: 153 → 1³ + 5³ + 3³ = 153
    
# num = int(input("Enter the Number: "))

# sum = 0
# temp = num

# while temp > 0:
#     digit = temp % 10
#     sum += digit ** 3
#     temp //= 10
# if  sum == num:
#     print("Armstrong Number")
# else:
#     print("Not a Armstrong Number")

# Check whether a number is palindrome. 
# Example: 121 → Palindrome

# num = int(input("Enter the Number:"))
# rev = int(str(num)[:: -1])

# if num == rev:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")


# Count vowels in a string
# Input: "python"

# s = "python"
# count = 0
# for ch in s:
#     if ch in "aeiouAEIOU":
#         count += 1
# print("Number of vowels:", count)


# Check palindrome string
# Input: "madam"
# Output: Palindrome

# s = "madam"
# if s in s[:: -1]:
#     print("Palindrome")
# else:
#     ("Not a palidrome")


#Count words in a sentence

# sentence = "I love Python Programming"
# words = sentence.split()
# count = len(words)

# print("Number of words:", count)



#Find duplicate characters in string

# s = "programming"
# duplicates = []
# for ch in s:
#     if s.count(ch) > 1 and ch  not in duplicates:
#         duplicates.append(ch)
# print("Duplicate character:", duplicates)



# Find largest & smallest element
# Without using max() and min().

# arr = [4, 6, 7, 8, 9]
# largest = arr[0]
# smallest = arr[0]
# for num in arr:
#     if num > largest:
#         largest = num
#     if num < smallest:
#         smallest = num

# print("largest", largest)
# print("smallest", smallest)

#with using of max(), min ()

# arr = [2, 7, 7, 8, 3, 9]
# largest = max(arr)
# smallest = min(arr)
# print("Largest", largest)
# print("Smallest", smallest)



#Remove duplicates from list

#Method 1: Using set()

# arr = [1, 2, 2, 3, 4, 4, 5, 5,]
# unique = list(set(arr))
# print(unique)

#Method 2: Without using set()

# arr = [1, 2, 2, 3, 4, 4, 5]
# unique = []
# for i in  arr:
#     if i not in unique:
#         unique.append(i)
# print(unique)

#Method 3: Using dict.fromkeys()

# arr = [1, 2, 2, 3, 4, 4, 5]
# unique = list(dict.fromkeys(arr))
# print(unique)

# Reverse a list
# Without using reverse()

#Method 1: Using slicing

# arr = [1,2,3,4,5,6]
# rev = arr[:: -1]
# print(rev)

#Method 2: Using loop

# arr = [1,2,3,4,5]
# rev = []
# for i in range(len(arr) -1, -1, -1):
#     rev.append(arr[i])
# print(rev)

#Method 3: Using insert()

# arr = [1,2,3,4,5]
# rev = []
# for i in arr:
#     rev.insert(0,i)
# print(rev)

# with reverse
 
# arr = [1,2,3,4]
# arr.reverse()
# print(arr)

#Find sum of list elements

# arr = [1,2,34,5,]
# total = sum(arr)
# print("Sum:", total) sum() is the easiest and most Pythonic way

# Method 2: Using a loop
# arr = [1,2,3,4]
# total = 0
# for num in arr:
#     total += num

# print("Sum:", total)

# Count frequency of elements in list
# Example:
# [1, 2, 2, 3, 3, 3]

# from collections import Counter

# num = [1,1,1,2,2,3,3,3,4,4,4,4]
# freq = Counter(num)
# print(freq)

# # Method 2: Using a dictionary
# num = [1,2,2,3,3,3,4,4,4,4]
# freq = {}
# for n in num:
#     if n in freq:
#         freq[n] += 1
#     else:
#         freq[n] = 1
# print(freq)

# Sort dictionary by values
# Ascending order (by values)
# my_dict = {'a': 3, 'b': 1, 'c': 2}

# sorted_dict = dict(sorted(my_dict.items(), key=lambda x: x[1]))

# print(sorted_dict)

# Descending order (by values)

# my_dict = {'a': 3, 'b': 1, 'c': 2}

# sorted_dict = dict(sorted(my_dict.items(), key=lambda x: x[1], reverse=True))

# print(sorted_dict)

# Function to check even or odd

# def is_even_or_odd(n):
#     if n % 2 == 0:
#         return "Even"
#     else:
#         "odd"
# print(is_even_or_odd(5))  # Odd
# print(is_even_or_odd(10)) # Even

# Function to count vowels



# def count_vowels(test):
#     vowels = "aeiouAEIOU"
#     return sum(1 for char in test if char in vowels)
# count_vowels("Hello World")  
# print(count_vowels("Hello World"))


#File Handling
#Read a file and count lines
# def count_lines(filename):
#         with open(filename, "r") as file: 
#                 return sum(1 for line in file)
# print(count_lines("example.txt")) # manually create a file example.txt in same directory
# with → auto-closes the file
# "r" → file must already exist



#Write user input to a file

# user_input = input("Enter something to Save:")
# with open("example.txt", "w") as file:
#     file.write(user_input)
# print("User input saved")

# If you want multiple lines until the user types "exit", you could do:

# with open("example.txt", "w") as file:
#     while True:
#         user_input = input("Enter text (type 'exit' to stop): ")
#         if user_input.lower() == "exit":
#             break
#         file.write(user_input + "\n")

# print("All input has been saved to example.txt")

# Swap two numbers
# Using function.

# def swap (a, b):
#     return b, a
# x = 6
# y = 9
# print("Before swapping: x=",x, "y =", y)
# x, y = swap(x, y)
# print("After swapping x=", x, "y =", y)



#Find common elements between two lists

# Using sets
# list1 = [1,2,3,4,5,6,7]
# list2 = [3,4,6,8,9]

# common = list(set(list1) & set(list2))
# print(common)

# Check list is empty or not

# my_list = [1,2,3,4]
# if not my_list:
#     print("List is empty")
# else:
#     print("List is not empty")

# my_list = []

# if not my_list:
#     print("List is empty")
# else:
#     print("List is not empty")

# Generate random password
#Basic random password
# import random
# import string
# length = 12 #length password

# characters = string.ascii_letters + string.digits + string.punctuation
# password = ''.join(random.choice(characters) for _ in range(length))
# print(password)

#More secure version

# import string
# import secrets

# length = 8

# characters = string.ascii_letters + string.digits + string.punctuation
# password = ''.join(secrets.choice(characters) for _ in range(length))
# print(password)

# Read environment variable

# import os
# value = os.environ.get('MY_VAR')

# if  value:
#     print(f"MY_VAR = {value}")
# else:
#     print("MY_VAR is not set")

# create and read
# import os
# os.environ['MY_VAR'] = "Helloworld"
# value = os.environ.get('MY_VAR')

# if value:
#     print(f"MY_VAR = {value}")
# else:
#     print("MY_VAR is not set")

# Check if file exists 

# from pathlib import Path
# if Path("/home/opstree/Python/example.txt").exists():
#     print("File exists")

# from pathlib import Path
# file_path = Path("example.txt").resolve()
# print(file_path)

# getting the exact Path

# from pathlib import Path

# BASE_DIR = Path(__file__).parent
# file_path = BASE_DIR / "example.txt"

# print(file_path)

#Run Linux command using Python

# import subprocess
# result = subprocess.run(
#     ["ls", "-l", "/home"],
#     capture_output=True,
#     text=True
# )
# print(result.stdout)
# print(result.stderr)

#for pwd command

# import subprocess
# result = subprocess.run(
#     ["pwd", "ls"],
#     capture_output=True,
#     text=True
# )
# print(result.stdout)