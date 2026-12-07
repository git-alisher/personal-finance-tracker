def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    Addition = add(a, b)
    print(Addition)
    Subtraction = subtract(a, b)
    print(Subtraction)
    Multiplication = multiply(a, b)
    print(Multiplication)
    Division = divide(a, b)
    print(Division)
except ValueError:
    print("Enter a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
