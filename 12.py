# Python program to understand functions and recursion

# Function to add two numbers
def add(a, b):
    return a + b

# Calling the function
result = add(10, 20)
print("Sum:", result)

# Recursive function to find factorial
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Calling recursive function
num = 5
print("Factorial of", num, "is:", factorial(num))