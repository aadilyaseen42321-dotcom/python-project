import random

n = random.randint(1, 100)
Guesses = 0

while True:
    a = int(input("Guess the number: "))
    Guesses += 1

    if a < n :
        print("Higher number please ")

    elif a> n :
        print("Lower the number Please")
    else:
        print(f"you guessed it! The number was -> {n} ")
        print(f"Total Attempts to Guess: {Guesses}")
        break
 