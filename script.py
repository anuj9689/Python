#Write a program to print:
#name = "Anuj Singh"
#print(name)

#Write a program to take user name and print:
#name = input("Enter Your Name:")
#print(name)
#For greet like good mrng or hello
#name = input("Enter Your Name:")
#print("hello", name)

#Write a program to store a number and print its data type.
#number = 10
#print(type(number)) data type init
#number = 10.5
#print(type(number)) data type float
#name = "Anuj"
#print(type(name)) data type string
#is_raining = True
#print(type(is_raining)) data type bool
#tools = ("Git", "Jenkins", "docker",) data type tuple : immutable mean not changeable.
#print(type(tools))
#fruits = ["apple", "banana", "orange"] data type list mutable means changeabl.
#print(type(fruits))

#server = {
 #   "name": "EC2",
 #   "os": "Ubuntu"
#}
#print(type(server)) data type dict
#id = {1,2,3,}
#print(type(id)) data type set

# Take two numbers from user and print their sum.

#a = float(input("Enter First number:"))
#b = float(input("Enter the Second number:"))
#print("Sum", a +b ) for example you can not take one number as float and int both must be int or float.

#a = int(input("1st Number:"))
#b = int(input("2nd Number:"))
#print("Difference", a - b) for subtraction we use difference.

#a = float(input("1st number:"))
#b = float(input("2nd Number:"))
#print("Product", a * b)

#Take input as string and convert it into integer.

#a = input("Enter the number:") # input is  string
#num = int(a) # convert to integer
#print(num)
#input() always takes input as a string in Python.

#input() always takes input as a string in Python.

##"Enter a number: " is just a message shown to the user.

#Whatever the user types is stored in the variable s.
#s will be "25" (a string, not a number).
# int() is a type conversion function.

#int() is a type conversion function.

#It converts the string s into an integer.

#The converted value is stored in num.
#example: s = "25" ---- num = 25(integer)
#This works only if the string contains a valid integer.

#If the input is "abc" or "12.5", Python will raise a ValueError.

# condition if – elif – else
#marks = 75
#if marks >= 90:
# print("Grade A")
#elif marks >= 60:
 #print("Grade B")
#else:
# print("Grade C")

# Write a program to check if a number is even or odd.

#num = int(input("Enter the number:"))

#if num % 2 == 0:
#    print("The number is Even")
#else:
#    print("the number is odd")


#Write a program to check whether a number is:
# positive
# negative
# Zero

#num = int(input("Enter the Number"))

#if num > 0:
#    print("Positive")
#elif num < 0:
#   print("Negative")
#else:
#    print("Zero")

#Write a program to check if a person is eligible to vote (age ≥ 18).

#age = 20
#if age >= 18:
#    print("Enter the Vote:")
#else: 
#    print("Not Vote")



#Print numbers 1 to 10
#Use a for loop.

#for i in range(1, 11): 
#   print(i)

 # i is a variable. It stores the current value each time the loop runs.On each loop, i takes the next number from range(1, 11).


#in is a keyword.

#It means “take values from.”
#Here, it tells Python to take values from range(1, 11) one by one.

#range is a built-in function.
#It generates a sequence of numbers.

#Print numbers 1 to 10. using while loop

#i = 1
#while i <= 10:
#    print(i)
#    i = i + 1

#i = 1 → starts the counter at 1
#while i <= 10: → loop runs as long as i is 10 or less
#print(i) → prints the current number
#i = i + 1 → increases i by 1 each time so the loop can end

#Take a number from user and print its table. (Using For loop)

#num = int(input("Enter the Number:"))

#for i in range(1, 11):
#    print(num, "*", i, "=", num * i) 

# using while loop for same question

#num = int(input("Enter the number:"))
#i = 1
#while i <= 10:
#   print(num, "x", i, "=", num * i)
#    i = i + 1

#Take N from user and print the sum. (using while loop)

#n = int(input("Enter the number:"))
#sum = 0
#i = 1
#while i <= n:
#    sum = sum + 1
#    i = i + 1
#    print("Sum =", sum)

#Take a string and print its length.

#s = input("Enter a string:")
#print(len(s))

#Reverse a string
#s = input("Enter the string:")
#print(s[::-1]) #[::-1] slices the string from end to start, effectively reversing it.

#Create a list of 5 numbers and print them.

#numbers = [1,2,3,4,5]
#print(numbers)

#Find maximum number in a list
#numbers = [10, 13, 45, 72]
#print(max(numbers)) 
# #We use max() because it is a built-in Python function that finds the largest value in a collection (like a list, tuple, or set) quickly and easily


#Without using max().

#numbers = [10, 25, 7, 42, 18]

#largest = numbers[0]   # assume first element is the largest

#for num in numbers:
#    if num > largest:
#        largest = num

#print(largest)

#Find how many elements are in a list.

#numbers = [1, 4, 5, 6,]
#print(len(numbers))

#Create a function that prints:
#def my_function():
#    print("Hello, this is a simple function")

#my_function()

#Create a function that takes two numbers and returns their sum.

#def add_numbers(a,b):
#     return a + b
# result = add_numbers(8, 6)
# print(result)

#Swap two numbers
#Without using third variable.

a = 5
b = 10

a = a + b  # a becomes 15
b = a - b  # b becomes 5
a = a - b  # a becomes 10

print("a =", a)
print("b =", b)

