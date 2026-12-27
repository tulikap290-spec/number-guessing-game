import random

secret = random.randint(1, 20)
attempts = 0

print("Welcome to Number Guessing Game!")
print("I picked a number between 1 and 20. Can you guess it?")

while True:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess < secret:
        print("Too low! Try a bigger number.")
    elif guess > secret:
        print("Too high! Try a smaller number.")
    else:
        print("Correct! You guessed it in", attempts, "attempts!")
        break
