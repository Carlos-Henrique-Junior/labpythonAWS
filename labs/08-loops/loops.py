"""Laboratório 8 — loop while (adivinhar número) e loop for (contar até 10)."""

import random

print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

number = random.randint(1, 10)
isGuessRight = False

while isGuessRight is not True:
    try:
        guess = input("Guess a number between 1 and 10: ")
    except EOFError:
        print("\nEntrada encerrada. O número era {}.".format(number))
        break
    if int(guess) == number:
        print("You guessed {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guessed {}. Sorry, that isn't it. Try again.".format(guess))

print("Count to 10!")

# range(0, 11) vai de 0 a 10: o limite superior não é incluído
for x in range(0, 11):
    print(x)
