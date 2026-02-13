#Flatten a nested list
# [1, [2, 3], [4, [5, 6]]]

# def flatten(lst):
#     result = []
#     for item in lst:
#         if isinstance(item, list):
#             result.extend(flatten(item))
#         else:
#             result.append(item)
#     return result
# nested_list = [1, [2, 3], [4, [5, 6]]]
# flat_list = flatten(nested_list)
# print(flat_list) 



# Find missing number in list

# Method 1: Using sum formula

# def find_missing_number(nums):
#     n = len(nums) + 1
#     expected_sum = n * (n + 1) // 2
#     actual_sum = sum(nums)
#     return expected_sum - actual_sum
# nums = [1,2,3,5]
# print(find_missing_number(nums))

# Method 2: Using a loop

# def find_missing_number(nums):
#     for i in range(nums[0], nums[-1]):
#         if i not in nums:
#             return i
# nums = [1,2,3,5]
# print(find_missing_number(nums))



# Find duplicate elements in list

# Using a set

# my_list = [1,2,2,3,4,4,5,5,6,7]
# seen = set()
# duplicates = set()

# for item in my_list:
#     if item in seen:
#         duplicates.add(item)
#     else:
#         seen.add(item)
# print(list(duplicates))



# Merge two dictionaries
# If key exists, add values.
# d1 = {'a': 10, 'b': 5}
# d2 = {'b': 5, 'c': 7}
# result = d1.copy()
# for k, v in d2.items():
#     result[k] = result.get(k, 0) + v
#     print(result)

# Using collections.Counter


# from collections import Counter
# d1 = {'a': 10, 'b': 5}
# d2 = {'b': 5, 'c': 7}
# result = dict(Counter(d1) + Counter(d2))
# print(result)


#Longest word in a sentence

# def longest_word(sentence):
#     words = sentence.split()
#     longest = max(words, key=len)
#     return longest
# sentence = "Longest word in Sentence"
# print(longest_word(sentence))

# Check anagram strings
# Example:
# "listen", "silent"

# def are_anagrams(s1, s2):
#     return sorted(s1) == sorted(s2)
# print(are_anagrams("listen", "silent"))


# Remove all special characters from string

# import re # re: regular expressions it is built in python library.

# s = "H@llo! Wørld#123"
# clean = re.sub(r'[^a-zA-Z0-9]', '', s)
# print(clean)  # HelloWrld123



# Use map() to square list elements

#using map()

# numbers = [1,2,3,4,5,6]
# squared = list(map(lambda x: x**2, numbers))
# print(squared)

# using function method
# numbers = [1,2,3,4,5,6]

# def square(x):
#     return x**2
# squared = list(map(square, numbers))
# print(squared)


# Use filter() to get even numbers

#using filter()

# nums = [1,2,3,4,5,6,7,8]
# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)


# Use reduce() to find product of list

# using reduce()

# from functools import reduce # This imports the reduce function from Python’s functools module.
# nums = [1,2,3,4,5,6]
# product = reduce(lambda x,y: x * y, nums)
# print(product)


# Write your own decorator
# Print execution time of a function

# import time
# from functools import wraps
# def timing_decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         start_time = time.time() #Records the current time before the function runs
#         result = func(*args, **kwargs)
#         end_time = time.time()
#         execution_time = end_time - start_time
#         print(f"Function '{func.__name__}' executed in {execution_time:.6f} seconds")
#         return result
#     return wrapper


# @timing_decorator
# def slow_function():
#     time.sleep(2)
#     print("Finished!")

# slow_function()


# Create a generator for Fibonacci series

# def fibonacci():
#     a, b = 0, 1
#     while True:
#         yield a
#         a, b = b, a + b

# fib = fibonacci()
    

# for _ in range(10):
#     print(next(fib))


# Difference between generator & list
# (Explain with example)
# list
# numbers = [x * 2 for x in range(5)]
# print(numbers)

# generator
# numbers = (x * 2 for x in range(5))
# for n in numbers:
#     print(n)


# Encapsulation example

# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self._balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount

#     def withdraw(self, amount):
#         if 0 < amount <= self._balance:
#             self._balance -= amount
#         else:
#             print("Insufficient balance")

#     def get_balance(self):
#         return self._balance
    
# account = BankAccount("Alice", 1000)

# account.deposit(500)
# account.withdraw(300)

# print(account.get_balance())  


# Method overriding

# class Animal:
#     def speak(self):
#         print("The animal make a sound")

# animal_obj = Animal()

# animal_obj.speak()


# override

# Parent class
class Animal:
    def speak(self):
        print("The animal makes a sound")

# Child class overriding the speak() method
# class Dog(Animal):
#     def speak(self):
#         print("The dog barks")

# # Create objects
# animal_obj = Animal()
# dog_obj = Dog()

# # Call methods
# animal_obj.speak()  # Calls parent method
# dog_obj.speak()     # Calls child method (overridden)

# Multiple inheritance 

# class Flyer:
#     def fly(self):
#         print("I can fly")

# class Swimmer:
#     def swim(self):
#         print("I can swim")

# class Duck(Flyer, Swimmer):
#     def quack(self):
#         print("Quack")

# donald = Duck()
# donald.fly()
# donald.swim()
# donald.quack()

from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):

    @abstractmethod
    def make_sound(self):
        pass

    def sleep(self):
        print("This animal is sleeping")


# Abstract Method------

# Subclass
# class Dog(Animal):
#     def make_sound(self):
#         print("Dog barks")


# class Cat(Animal):
#     def make_sound(self):
#         print("Cat meows")


# # Main / driver code
# def main():
#     dog = Dog()
#     cat = Cat()

#     dog.make_sound()
#     dog.sleep()

#     cat.make_sound()
#     cat.sleep()


# if __name__ == "__main__":
#     main()


# ------------Exception Handling --------------


# Create custom exception

# class MyCustomError(Exception):
#     """Custom exception for division errors."""
#     pass

# def divide(a, b):
#     if b == 0:
#         raise MyCustomError("Division  by zero is not allowed")
#     return a / b
# try:
#     divide(10, 0)
# except MyCustomError as e:
#     print(f"Caught custom error: {e}")


#Handle multiple exceptions



# try:
#     # Example code that may raise multiple exceptions
#     x = int(input("Enter a number: "))
#     y = 10 / x
#     print("Result:", y)

# except ValueError:
#     print("Error: You did not enter a valid integer.")

# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

# except (TypeError, NameError) as e:
#     print(f"Other error occurred: {e}")

# finally:
#     print("Execution finished, cleaning up if necessary.")


# ---------- Read large file line by line
 
# file_path = "example.txt"
# with open(file_path, "r", encoding="utf-8") as file:
#     for line in file:
#         line = line.strip()
#         print(line)

# Search a word in a file

# def search_word(filename, word):
#     with open(filename, 'r') as file:
#         content = file.read()
#         if word in content:
#             print(f'"{word}" found fi file.')   
#         else:
#             print(f'"{word}" found fi file.') 

# search_word('example.txt', 'python')

# Find and Print Line Numbers

# def search_word_in_file(filename, word):
#     with open(filename, 'r') as file:
#         found = False
#         for line_number, line in enumerate(file, start=1):
#             if word.lower() in line.lower():
#                 print(f'Found on line {line_number}: {line.strip()}')
#                 found = True
        
#         if not found:
#             print(f'"{word}" not found in file.')

# search_word_in_file('example.txt', 'pyhton')


#--------------------Multithreading & Multiprocessing -----------


#  Create a thread

# import threading
# import time
# def print_numbers():
#     for i in range(5):
#         print(f"Thread: {i}")
#         time.sleep(1)

# thread = threading.Thread(target=print_numbers)

# thread.start()

# for i in range(5):
#      print(f"Main: {i}")
#      time.sleep(1)

# thread.join()
# print("Done !")



# Threading Example (CPU-bound)

# import threading
# import time

# def cpu_task():
#     total = 0
#     for i in range(10_000_000):
#         total += i * i
#     print("Thread done")

# start = time.time()

# t1 = threading.Thread(target=cpu_task)
# t2 = threading.Thread(target=cpu_task)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# end = time.time()
# print("Threading Time:", end - start)


# Multiprocessing Example (CPU-bound)

# from multiprocessing import Process
# import time

# def cpu_task():
#     total = 0
#     for i in range(10_000_000):
#         total += i * i
#     print("Process done")

# if __name__ == "__main__":
#     start = time.time()

#     p1 = Process(target=cpu_task)
#     p2 = Process(target=cpu_task)

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()

#     end = time.time()
#     print("Multiprocessing Time:", end - start)


# Python + DevOps (REAL WORLD)

# Run shell command & capture output

# import subprocess

# def run_command(command):
#     try:
#         result = subprocess.run(
#             command,
#             capture_output=True,
#             text=True,
#             check=True
#         )
#         return result.stdout, result.stderr
#     except subprocess.CalledProcessError as e:
#         return e.stdout, e.stderr
    
# stdout, stderr = run_command(["ls", "-l"])

# print("Output:\n", stdout)
# if stderr:
#     print("Error:\n", stderr)



# Parse JSON file

# import json
# with open('data.json', 'r')as file:
#     data = json.load(file)
# print(data)

# print(data['City'])


# Read YAML file

# import yaml
# with open('config.yaml', 'r') as file:
#     data = yaml.safe_load(file)
# print(data)

# Monitor CPU & memory usage

# import psutil
# import time

# while True:
#     cpu = psutil.cpu_percent(interval=1)
#     memory = psutil.virtual_memory().percent
#     print(f"CPU: {cpu}%  | Memory: {memory}%")
#     time.sleep(1)



import copy

# Original nested list
original = [[1, 2], [3, 4]]

# Shallow copy
shallow = copy.copy(original)

# Deep copy
deep = copy.deepcopy(original)

shallow[0].append(99)  # modify nested list
print("Original:", original)  # [[1, 2, 99], [3, 4]]
print("Shallow:", shallow)    # [[1, 2, 99], [3, 4]]


