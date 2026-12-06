import random


def play_hangman():
    # 1. Predefined list of 5 words
    word_list = ["python", "coding", "intern", "system", "github"]

    # Select a random word
    secret_word = random.choice(word_list)
    word_length = len(secret_word)

    # Game state variables
    display = ["_"] * word_length
    guessed_letters = []
    lives = 6

    print("=== WELCOME TO HANGMAN ===")
    print(f"Guess the word! You have {lives} incorrect attempts allowed.\n")

    # 2. Main game loop
    while lives > 0 and "_" in display:
        print("Word: " + " ".join(display))
        print(f"Lives left: {lives}")
        if guessed_letters:
            print("Guessed letters: " + ", ".join(guessed_letters))

        guess = input("\nEnter a single letter: ").lower().strip()

        # 3. Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Invalid input! Please enter a single alphabet (a-z).\n")
            continue

        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try another letter.\n")
            continue

        guessed_letters.append(guess)

        # 4. Check guess against secret word
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.\n")
            for index in range(word_length):
                if secret_word[index] == guess:
                    display[index] = guess
        else:
            lives -= 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.\n")

    # 5. End of game result
    if "_" not in display:
        print(f"🎉 Congratulations! You won! The word was: '{secret_word}'")
    else:
        print(f"💀 Game Over! You ran out of lives. The word was: '{secret_word}'")


if __name__ == "__main__":
    play_hangman()