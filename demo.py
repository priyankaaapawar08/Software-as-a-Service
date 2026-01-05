# SaaS Demo: Factorial + Calculator

# ---------------- Factorial Program ----------------
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

num = 5
print("Factorial Demo:")
print(f"Factorial of {num} is {factorial(num)}\n")

# ---------------- Calculator Program ----------------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"

print("Calculator Demo:")
print("Addition of 5 + 3 =", add(5, 3))
print("Subtraction of 5 - 3 =", subtract(5, 3))
print("Multiplication of 5 * 3 =", multiply(5, 3))
print("Division of 5 / 3 =", divide(5, 3))
