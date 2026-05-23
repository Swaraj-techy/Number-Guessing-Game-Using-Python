import random

print("===== Number Guessing Game =====")

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

secret_number = random.randint(start, end)

attempts = 0

while True:

    guess = int(input(f"Guess the number ({start}-{end}): "))
    attempts += 1

    if guess < secret_number:
        print("Too Low!\n")

    elif guess > secret_number:
        print("Too High!\n")

    else:
        print(f"Congratulations! You guessed correctly in {attempts} attempts.")
        break
