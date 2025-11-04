# Calculator APP
# Alawode Wisdom Olabowale
# 100 Days of Code (Day 2)


# Operation functions
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 != 0:
        return n1 / n2
    else:
        print("Error: Cannot divide by 0.")
        return None


# Main loop
continue_calculating = True

while continue_calculating:
    # Input handling
    num1 = float(input("Input the first number: "))
    operation = input("Input the operation (+, -, *, /): ")
    num2 = float(input("Input the second number: "))

    # Operation logic
    result = None
    if operation == "+":
        result = add(num1, num2)
    elif operation == "-":
        result = subtract(num1, num2)
    elif operation == "*":
        result = multiply(num1, num2)
    elif operation == "/":
        result = divide(num1, num2)
    else:
        print("Invalid operation!")

    # Displaying result
    if result is not None:
        print(f"Result: {result}")

    #exit option
    choice = input("Do you want to continue? (yes/no): ")
    if choice.lower() != "yes":
        continue_calculating = False
        print("Calculator closed. Goodbye!")
