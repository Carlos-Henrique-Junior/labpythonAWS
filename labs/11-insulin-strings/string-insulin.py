"""Laboratório 11 — a sequência da insulina como string e o peso molecular.

Cada aminoácido tem um peso médio em daltons. Somando os pesos das cadeias
B e A (a insulina madura não tem o peptídeo C nem a sequência sinal), chega-se
ao peso aproximado de 5.808 Da.
"""

# Sequência completa da pré-proinsulina humana, em uma variável só
preproInsulin = (
    "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktr"
    "reaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
)

# Elementos da sequência
lsInsulin = "malwmrllpllallalwgpdpaaa"
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulin = "giveqcctsicslyqlenycn"
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"

insulin = bInsulin + aInsulin

print("The sequence of human preproinsulin:")
print(preproInsulin)
print("The sequence of human insulin, chain a: " + aInsulin)

# Pesos médios dos aminoácidos, em daltons
aaWeights = {
    "A": 89.09, "C": 121.16, "D": 133.10, "E": 147.13, "F": 165.19,
    "G": 75.07, "H": 155.16, "I": 131.17, "K": 146.19, "L": 131.17,
    "M": 149.21, "N": 132.12, "P": 115.13, "Q": 146.15, "R": 174.20,
    "S": 105.09, "T": 119.12, "V": 117.15, "W": 204.23, "Y": 181.19,
}

soma_aa = 0.0
for aa in insulin.upper():
    soma_aa += aaWeights[aa]

# Cada ligação peptídica perde uma molécula de água (18,015 Da)
peso = soma_aa - 18.015 * (len(insulin) - 1)

print("Soma dos aminoácidos livres: {:.1f} Da".format(soma_aa))
print("Peso molecular da insulina (massa de resíduo): {:.0f} Da".format(peso))
