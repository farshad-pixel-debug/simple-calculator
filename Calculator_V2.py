## simple calculator
x = input("Enter the first number: ")
y = input("Enter the second number: ")
operation = input("Enter the operation (+, -, *, /): ")

def calculate(x, y, operation):
    if operation == "+":
        return float(x) + float(y)
    elif operation == "-":
        return float(x) - float(y)
    elif operation == "*":
        return float(x) * float(y)
    elif operation == "/":
        if float(y) == 0:
            print("Error: Division by zero is not allowed.")
            return None
        else:
            return float(x) / float(y)
    else:
        print("Error: Invalid operation.")
        return None

result = calculate(x, y, operation)
if result != None:
    print("Result:", result)
else:
    print("Calculation could not be performed due to an error.")