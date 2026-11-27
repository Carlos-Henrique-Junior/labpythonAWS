"""Laboratório 7 — if, else e elif.

Duas partes: enviar pacote (if/else) e atendimento com múltiplas opções (elif).
Para rodar sem interação:
    printf 'yes\nstamps\n' | python3 conditionals.py
"""

userReply = input("Do you need to ship a package? (Enter yes or no) ")

if userReply == "yes":
    print("We can help you ship that package!")
else:
    print("Please come back when you need to ship a package. Thank you.")

userReply = input(
    "Would you like to buy stamps, buy an envelope, or make a copy? "
    "(Enter stamps, envelope, or copy) "
)

if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")
