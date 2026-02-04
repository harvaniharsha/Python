# 1. Addition function
def add(a, b):
    return a + b

# 2. Subtraction function
def subtract(a, b):
    return a - b

# 3. Multiplication function
def multiply(a, b):
    return a * b

# 4. Division function
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

# 5. Calculator function
def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", divide(a, b))

# # Call calculator
calculator()