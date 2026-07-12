
import random

words = ["apple", "mango", "grape", "banana", "orange"]

word = random.choice(words)

display = ["_"] * len(word)

chances = 6

while chances > 0 and "_" in display:

    print("Word:", " ".join(display))

    letter = input("Enter a letter: ")

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                display[i] = letter
    else:
        chances -= 1
        print("Wrong Guess!")
        print("Remaining Chances:", chances)

if "_" not in display:
    print("Congratulations! You Win!")
    print("The word is:", word)
else:
    print("Game Over!")
    print("The word was:", word)
