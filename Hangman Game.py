
import random

words = ["python", "apple", "computer", "school", "banana"]

secret_word = random.choice(words)
guessed_letters = []
attempts = 6

print("WELCOME TO HANGMAN GAME")

while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single letter!")
        continue

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

if attempts == 0:
    print("Game Over!")
    print("Correct word:", secret_word)
