import random
print("=" * 40)
print("HANGMAN GAME")
print("=" * 40)
print("Guess the hidden word.")
print("You have 6 lives.")
print("Good Luck!")
print()
words = ["python", "computer", "keyboard", "program", "network"]
secret_word = random.choice(words)
display = ["_"] * len(secret_word)
lives = 6
guessed_letters = []
while "_" in display and lives > 0:
    print("\nWord:", " ".join(display))
    print("Lives Left:", lives)
    print("Guessed Letters:", " ".join(guessed_letters))
    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)
    if guess in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
        print("Correct Guess!")
    else:
        lives -= 1
        print("Wrong Guess!")
if "_" not in display:
    print("\n" + "=" * 40)
    print("CONGRATULATIONS!")
    print("You guessed the word:", secret_word.upper())
    print("Lives Remaining:", lives)
    print("=" * 40)
else:
    print("\n" + "=" * 40)
    print("GAME OVER!")
    print("The correct word was:", secret_word.upper())
    print("=" * 40)