from random import randint


answer = randint(1, 10)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number from 1 to 10: "))
        if not 1 <= guess <= 10:
            print("Please enter a number from 1 to 10.")
            continue

        attempts += 1
        if guess < answer:
            print("Too low! Try again.")
        elif guess > answer:
            print("Too high! Try again.")
        else:
            unit = "guess" if attempts == 1 else "guesses"
            print(f"You guessed it in {attempts} {unit}!")
            break
    except ValueError:
        print("Please enter a whole number.")
    except (EOFError, KeyboardInterrupt):
        print("\nThanks for playing!")
        break
