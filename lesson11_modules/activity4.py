import random


while True:
    random_number=random.randint(1,100)

    userinput=int(input("Guess a number between 1 and 100: "))
    while userinput!=random_number:
        if userinput<random_number:
            print("Your guess is too low    . Try again.")
        elif userinput>random_number:
            print("Your guess is too high. Try again.")
        userinput=int(input("Guess a number between 1 and 100: "))
    print("You Won")
    yeah=("do u want to play again? (y/n):")

    if yeah!="y":
        print("Thanks for playing!")
        break
