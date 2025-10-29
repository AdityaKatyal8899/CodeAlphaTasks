import random
word_list = ["PYTHON", "PROGRAMMING", "COMPUTER", "DEVELOPER", "ALGORITHM", "KEYBOARD", "FUNCTION"]

secret_word = random.choice(word_list).upper() 
word_length = len(secret_word)

lives = 6

guessed_letters = []
display = ["_" for _ in range(word_length)]

print("Welcome to Hangman!")
print(f"The word has {word_length} letters.")

def draw_hangman(lives_remaining):
    stages = [
        """
           -----
           |   |
               |
               |
               |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
         -------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
         -------
        """
    ]
    print(stages[lives_remaining])


end_of_game = False

while not end_of_game:
    draw_hangman(lives)
    print(f"\n{' '.join(display)}") # Display the current guessed word (e.g., P Y T H O N)
    print(f"Lives remaining: {lives}")
    print(f"Guessed letters: {', '.join(sorted(guessed_letters))}") # Show guessed letters

    guess = input("Guess a letter: ").upper()
    if not guess.isalpha() or len(guess) != 1:
        print("Invalid input. Please enter a single letter.")
        continue # Ask for input again

    if guess in guessed_letters:
        print(f"You've already guessed '{guess}'. Try a different letter.")

    guessed_letters.append(guess) 

    if guess in secret_word:
        print(f"Good guess! '{guess}' is in the word.")
        for position in range(word_length):
            letter = secret_word[position]
            if letter == guess:
                display[position] = letter
    else:
        print(f"Oh no!, '{guess}' is not the correct Answer. You lost a life.")
        lives -= 1
    if "_" not in display:
        end_of_game = True
        print(f"\n{' '.join(display)}")
        print("Congratulations! You've guessed the word!")
        print("YOU WIN!")
    if lives == 0:
        end_of_game = True
        draw_hangman(lives)
        print(f"\n{' '.join(display)}")
        print("You've run out of lives!")
        print(f"The word was: {secret_word}")
        print("GAME OVER!")

print("\nThanks for playing!")