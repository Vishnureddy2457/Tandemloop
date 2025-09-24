# Create a small calculator which performs operations such as Addition, Subtraction, Multiplication and Division using class. Calculator inputs :> ‘a’, ‘b’ and ‘type of operation’ Datatype :> ‘a’ = double, ‘b’ = double, ‘type of operation’ = string


# CODE: Calculator using Class

class Calculator:
    def __init__(self, a, b, operation):
        if operation == "add":
            print(a + b)
        elif operation == "subtract":
            print(a - b)
        elif operation == "multiply":
            print(a * b)
        elif operation == "divide":
            if b != 0:
                print(a / b)
            else:
                print("Division by zero not allowed")
        else:
            print("Invalid operation")

a = float(input("Enter a: "))
b = float(input("Enter b: "))
op = input("Enter operation (add, subtract, multiply, divide): ").lower()
Calculator(a, b, op)

