import random

secret_number = random.randint(1, 100)
max_attempts = 5
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print("You have 5 attempts to guess it.")

while attempts < max_attempts:
    input_number = int(input("Enter your guess: "))

    attempts += 1

    if input_number < secret_number:
        print("Too low! Try again.")

    elif input_number > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number!")
        print("You guessed it in", attempts, "attempts.")
        break

if attempts == max_attempts and input_number != secret_number:
    print("Game Over! You used all your attempts.")
    print("The secret number was:", secret_number)