import random

WORDS = [
    "python", "planet", "garden", "puzzle", "rocket", "bridge",
    "castle", "dragon", "forest", "guitar", "island", "jungle",
    "kitchen", "lantern", "mountain", "network", "orchard", "pirate",
]

STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]

MAX_WRONG = len(STAGES) - 1


def display_word(word, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("\n=== HANGMAN ===")
    print(f"I'm thinking of a {len(word)}-letter word. You can miss {MAX_WRONG} times.")

    while wrong < MAX_WRONG:
        print(STAGES[wrong])
        print("\nWord:", display_word(word, guessed))
        print("Guessed:", " ".join(sorted(guessed)) or "-")

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print(f"You already guessed '{guess}'.")
            continue

        guessed.add(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed for letter in word):
                print("\nWord:", display_word(word, guessed))
                print(f"\nYou won! The word was '{word}'.")
                return
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word. ({MAX_WRONG - wrong} misses left)")

    print(STAGES[wrong])
    print(f"\nYou lost! The word was '{word}'.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()