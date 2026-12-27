## number guessing game using python
import random

lowest_num = 1
highest_num = 200

answer = random.randint(lowest_num, highest_num)
print(answer)

guesses = 0

print("Python number guessing")
print(f"Select num from {lowest_num} to {highest_num}")

while True:
    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print("Warning: out of range")
            print(f"Select num from {lowest_num} to {highest_num}")

        elif guess < answer:
            print("Too low! Try again")

        elif guess > answer:
            print("Too high! Try again")

        else:
            print(f"Correct answer was {answer}")
            print(f"Number of guesses: {guesses}")
            break

    else:
        print("Invalid input")
        print(f"Select num from {lowest_num} to {highest_num}")
