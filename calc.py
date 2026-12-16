def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def square(a):
    return a ** 2
    # Added square function that returns the square of a number

def power(a, b):
    return a ** b
# added square root function

#Added absolute function that returns the absolute value of a number
def absolute(a):
    return abs(a)

def modulus(a, b):
    if b == 0:
        return "Cannot perform modulus by zero"
    return a % b
print("Calculator")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", multiply(a, b))
print("Division:", divide(a, b))
print("Square: ", square(a))
print("Power: ", power(a, b))
print("Absolute:", absolute(a))
print("Modulus: ", modulus(a, b))
