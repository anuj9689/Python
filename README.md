# Python
-------  Python ---------------
python: Python is one of the general purpose, high level, object oriented and Interpreted programming lanuage.
# pyhton developed by Guido van Rossum.
# python is managed by psf (python software foundation).
# Official websit www.python.org 
# Python does not support backward compatibility. for ex: jaise ki python me 3 version agar chal rha hai toh version 2 k sath compatible nhi hoga version 3.
# highlevel launguage means: human readable lowlevel means: machine understandable.


------------------------- Variable --------------
Variable: A variable is a name that stores a value in memory.
For example: Think of it like a box with a label.
like: Password: 1234
password - varibale
1234 - value stored in it.
###### Why variable are used ?
1)Store data
2)Reuse values
3)Change values easily
4)Make code readable

---------- Interpreter and Compiler -------------
#Interpreter: An interpreter translates and executes the program line by line.
How it works
1)Reads one line of code
2)Converts it to machine code
3)Executes it immediately
4)Moves to the next line.

Complier: A compiler translates the entire program at once into machine code.
How it works
1)Reads the full program
2)Checks for errors
3)Converts it into an executable file
4)Executes the program

# In Python, input() is a built-in function used to take input from the user at runtime (from the keyboard).

-------------------If and else ------------
In Python, if and else are used to make decisions based on conditions.

if condition:
    # code runs if condition is True
else:
    # code runs if condition is False
elif:
 # It is used to check another condition if the previous if condition is False.
 For example:
 marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")


% this sign means modulus:

what is %(Modulus) in Python?
The modulus operator (%) is used to find the remainder when one number is divided by another.

---------------- Loops -----------------
A loop is a concept used in programming (and also in math and everyday language) that means repeating something.


In programming
A loop lets a computer run the same block of code multiple times without writing it over and over.
Example (simple explanation):

“Print Hello 5 times”
Instead of writing print("Hello") five times, you use a loop.


Common types of loops:

For loop – repeats a set number of times

While loop – repeats while a condition is true.

Example in Python:

for i in range(5):
    print("Hello")

This prints Hello five times.


# vs code for multiple line comment  select multiple line first Ctrl + /

# Fibonacci Series: The Fibonacci series is a sequence of numbers where each number is the sum of the two preceding ones.

Example
The Fibonacci series looks like this:
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

# Armstrong number: An Armstrong number (also called a Narcissistic number) is a number that is equal to the sum of its digits each raised to the power of the number of digits.

For 3-digit numbers, each digit is raised to the power 3.
1³ + 5³ + 3³
= 1 + 125 + 27
= 153

# palindrome number: A palindrome number reads the same forwards and backwards.
example : 121 , 242

# sentence.split()
Splits the sentence wherever there is a space
Returns a list of words


# What does append() mean?
duplicates.append(ch)
append() is a list method
It adds one element to the end of the list
a = [1, 2, 3]
a.append(4)
print(a)
Output
[1, 2, 3, 4]

# extend()

# What it does
Adds multiple elements to the list
Each element of the iterable is added individually
Syntax
list.extend(iterable)
Example
a = [1, 2, 3]
a.extend([4, 5])
print(a)
Output
[1, 2, 3, 4, 5]

# min() and max() are called built-in functions in Python ✅

More specifically:
They are built-in Python functions
Used to find the minimum and maximum value in an iterable (like a list, tuple, etc.)

# set() is a built-in data type in Python used to store a collection of unique elements.

# What is a set?

A set:
Stores only unique values (no duplicates)
Is unordered (no fixed position / index)
Is mutable (can be changed)

# dict.fromkeys() is a built-in dictionary method in Python used to create a new dictionary from a sequence of keys.
 Syntax
dict.fromkeys(keys, value)

keys → iterable (list, tuple, string, etc.)
value → optional (default is None)

<What does {} mean in Python? --> -->
This creates an empty dictionary.
A dictionary stores data in key : value pairs.

# What is lambda in Python? -->

👉 lambda is a way to create a small anonymous function (a function without a name).

# What is a Function in Python?

👉 A function is a reusable block of code that performs a specific task.

Instead of writing the same code again and again, you put it inside a function and call it whenever needed.

# import is how Python brings in extra tools so you can use them.

What import means (simple)

import means:
“I want to use code that already exists in another file or library.”
Python doesn’t load everything by default—import tells Python what you need.


# subprocess
Imports Python’s subprocess module, which lets you run system (Linux) commands from Python.

# Flatten nested ------

“Flatten nested” (or flattening a nested structure) means turning something that contains layers inside layers into a single, one-level list.

Simple idea
If you have a list inside a list (nested lists), flattening removes the inner list boundaries.
Nested list:
[1, [2, 3], [4, [5, 6]]]



# Counter is a special type of dictionary in Python that is used to count things.

# Anagram: An anagram is a word or phrase formed by rearranging the letters of another word or phrase, using all the original letters exactly once.

Essentially, two words are anagrams if they contain the same letters in the same quantity, just in a different order.
Examples:
"listen" → "silent" ✅

# What is sorted() in Python?

sorted() is a built-in Python function that:
takes any iterable (like a string, list, tuple)
returns a new list
with the elements arranged in ascending order

| Feature      | List                     | Generator                 |
| ------------ | ------------------------ | ------------------------- |
| Memory usage | High (stores all values) | Low (one value at a time) |
| Creation     | Immediate                | Lazy (on demand)          |
| Syntax       | `[ ]`                    | `( )`                     |
| Reusable     | Yes                      | No (one-time use)         |
| Indexing     | Yes                      | No                        |

