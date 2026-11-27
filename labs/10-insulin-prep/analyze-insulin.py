"""Laboratório 10 — limpar a sequência da pré-proinsulina e separar as cadeias.

O arquivo de origem (preproinsulin-seq.txt) imita o download do NCBI, com
cabeçalho ORIGIN, numeração de linha, espaços e o marcador final //.
Este script limpa por regex e confere os 110 aminoácidos.
"""

import re
from pathlib import Path

AQUI = Path(__file__).parent

bruto = (AQUI / "preproinsulin-seq.txt").read_text()

# remove ORIGIN, os números de linha, as barras finais e tudo que não é letra
limpa = re.sub(r"[^a-zA-Z]", "", bruto.replace("ORIGIN", "").replace("//", "")).lower()

print("Comprimento:", len(limpa))
print("Sequência:", limpa)
assert len(limpa) == 110, "a sequência limpa deveria ter 110 aminoácidos"

cadeias = {
    "lsinsulin-seq-clean.txt": limpa[0:24],     # 1-24, sequência sinal
    "binsulin-seq-clean.txt": limpa[24:54],     # 25-54, cadeia B
    "cinsulin-seq-clean.txt": limpa[54:89],     # 55-89, peptídeo C
    "ainsulin-seq-clean.txt": limpa[89:110],    # 90-110, cadeia A
}

for nome, trecho in cadeias.items():
    (AQUI / nome).write_text(trecho + "\n")
    print(f"{nome}: {len(trecho)} caracteres")
