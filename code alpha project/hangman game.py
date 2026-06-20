import random

# List of words
words = ["apple", "banana", "mango", "grape", "orange"]

# Select random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of chances
chances = 6

print("Welcome to Hangman Game!")

while chances > 0:

    # Display word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in word:
        print("Correct Guess!")
        guessed_letters.append(guess)
    else:
        chances -= 1
        print("Wrong Guess!")
        print("Remaining Chances:", chances)

# Lose condition
if chances == 0:
    print("\nGame Over!")
    print("The word was:", word)
