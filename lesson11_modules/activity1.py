import random

playing=True

number=str(random.randint(1,9))

print("Welcome to the guessing game!")
print("I'm thinking of a number between 1 and 9.")
print("You have 3 tries to guess the number.")
counter=0
while playing==True:
    if counter==3:
        print("Sorry, you've used all your tries. The number was " + number)
        break
    counter+=1
    guess=input("Enter your guess: ")
    if guess==number:
        print("Congratulations! You guessed the number!")
        print("The number was " + number)
        break
    else:
        print("Sorry, that's not the number. Try again.")
