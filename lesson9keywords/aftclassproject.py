import math

try:
    user_input = input("Enter a number: ")
    change=input("Enter the number you gave to the shopkeeper: ")

    print("The change you will get is: ", int(change)-int(user_input))
except ValueError:
    print("Please enter a valid number.")
