"""Laboratório 3 — Strings: tipo, concatenação, entrada e formatação.

O laboratório original pede entrada do usuário. Aqui a entrada é lida do
teclado; para rodar sem interação, use:
    printf 'Maria\nblue\ndog\n' | python3 strings.py
"""

myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the data type " + str(type(myString)))

# concatenação
firstString = "water"
secondString = "fall"
thirdString = firstString + secondString
print(thirdString)

# entrada do usuário
name = input("What is your name? ")
print(name)

color = input("What is your favorite color?  ")
animal = input("What is your favorite animal?  ")

print("{}, you like a {} {}!".format(name, color, animal))
