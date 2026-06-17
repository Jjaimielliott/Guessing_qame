import random

choice = "yes"
while choice == "yes":

    secret_number = random.randint(1, 100)

    print("Welcome to the Guessing Game!")
    print("I have chosen a number between 1 and 100.")

    guess = int(input("Guess a number: "))
    attempts = 0


    while guess != secret_number:

        attempts += 1

        if guess < secret_number:
            print("Guess is smaller than number, Please Try again")

        elif guess > secret_number:
            print("Guess is greater than secret number, Please Try again")

        guess = int(input("Try Again: "))


    if guess == secret_number:
        print("Correct")

    print(f"it took you:"+ str(attempts) + " Guess to complete")
    choice = (input("DO YOU WANT TO PLAY AGAIN yes / no")).lower()

choice = "yes"

print("Thanks for playing!")
















