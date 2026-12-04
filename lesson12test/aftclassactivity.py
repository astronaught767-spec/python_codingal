print("Welcome to calculator")

try:
    operation = input("Enter the operation you want to perform (+, -, *, /): ")
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    if operation == "+":
        def add(a,b):
            return a+b
        print("The result is: ", add(a,b))
    elif operation == "-":
        def subtract(a,b):
            return a-b
        print("The result is: ", subtract(a,b))
    elif operation == "*":
        def multiply(a,b):
            return a*b
        print("The result is: ", multiply(a,b))
    elif operation == "/":
        try:
            def divide(a,b):
                return a/b
            print("The result is: ", divide(a,b))
        except ZeroDivisionError:
            print("Division by 0 is error")

    else:
        print("Invalid operation. Please enter one of +, -, *, /.")
except ValueError:
    print("Invalid input. Please enter numeric values.") 
