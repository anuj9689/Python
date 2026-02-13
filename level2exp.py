# Write a program to check whether a number is prime.

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a prime number")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not a prime number")
            break
    else:
        print("Prime number")


--------------- explaination ----------------

num = int(input("Enter a number: "))

Takes a number from the user.
input() reads input as a string, so int() converts it into an integer.

if num <= 1:
    print("Not a prime number")

Prime numbers are greater than 1.
If the number is 0, 1, or negative, it is not prime.

else:
    for i in range(2, int(num ** 0.5) + 1):
    
# The loop checks if num has any divisors.
# We start from 2 because 1 divides every number.
# We only check up to √num (num ** 0.5) because:
# If a number has a factor greater than √n, it must also have one smaller than √n.

        if num % i == 0:
            print("Not a prime number")
            break
# % (modulus) checks the remainder.
# If num % i == 0, then i divides num completely.
# That means the number is not prime, so we print the result and stop the loop using break.
    else:
        print("Prime number")
# This else belongs to the for loop, not the if.
# It runs only if the loop finishes without hitting break.
# That means no divisor was found → the number is prime.

for i in range(2, int(num ** 0.5) + 1):

# Break it into simple parts
#  for i in range(...)
# This is a loop.
# It repeats the check many times.
# i is the number used for checking division.

range(2, ...)

# The checking starts from 2.
# We don’t start from 1 because every number is divisible by 1.

num ** 0.5

# This means square root of num.
# Example:
# If num = 16 → square root = 4
# If num = 25 → square root = 5

int(num ** 0.5) + 1

# int() removes the decimal part.
# +1 makes sure the last number is also checked.

#Write a program to find the factorial using: for loop

num = int(input("Enter a number: "))

fact = 1
for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)

fact = 1
# A variable fact is created to store the factorial
# 🔹 It starts with 1 because factorial multiplication always starts from 1

#for i in range(1, num + 1):

# A for loop is used to repeat steps
#  range(1, num + 1) means:
# Start from 1
# End at num
#  If num = 5, loop runs for:
# i = 1, 2, 3, 4, 5

    #fact = fact * i
# 




#Check whether a number is an Armstrong number.
#Example: 153 → 1³ + 5³ + 3³ = 153
    
num = int(input("Enter the Number: "))

sum = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if  sum == num:
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")

# sum = 0
# Initializes a variable sum to store the sum of cubes of digits
# Starts from 0 because we will keep adding values


# temp = num
# Stores the original number in temp
# This is done because num should not be changed
# temp will be used for digit extraction

# while temp > 0:
# Loop runs as long as temp is greater than 0
# Each loop processes one digit

# digit = temp % 10
# % 10 gives the last digit of the number

# sum += digit ** 3
# digit ** 3 means digit raised to power 3
# Adds the cube of the digit to sum

# Example:
# 3³ = 27 → sum = 27

#temp //= 10

#// 10 removes the last digit
##Example:
#temp = 153 → temp = 15

# if sum == num:
# Compares the calculated sum with the original number
# If both are equal, the number is an Armstrong number


# Count vowels in a string
# Input: "python"

# name = "Anuj Pratap Singh"
# count = 0
# for ch in name:
#     if ch in "aeiouAEIOU":
#         count += 1
# print("Enter the Number:", count)   


# Method 2: Using a dictionary
# num = [1,2,2,3,3,3,4,4,4,4]
# freq = {}
# for n in num:
#     if n in freq:
#         freq[n] += 1
#     else:
#         freq[n] = 1
# print(freq)

Descending order (by values)

# Function to check even or odd


# def is_even_or_odd(n):
#     if n % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

def is_even_or_odd(n):
This line defines a function named is_even_or_odd.
n is the parameter (the number you want to check).

#  if n % 2 == 0:
# % is the modulus operator.
# n % 2 gives the remainder when n is divided by 2.
# If the remainder is 0, the number is even.
# So this line checks: “Is n divisible by 2?”

#  return "Even"
# If the condition is true, the function returns the string "Even".


