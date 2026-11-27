# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: armazena as sequencias da pre-proinsulina humana e
# de suas cadeias em variaveis de texto (`str`), junta as cadeias `bInsulin` e
# `aInsulin` em `insulin`, exibe sequencias no console usando `print()`,
# conta cada aminoacido presente em `insulin`, calcula o peso molecular
# aproximado somando contagem vezes peso de cada aminoacido e calcula o
# percentual de erro em relacao ao peso molecular real aceito (`5807.63`).
#
# Analogia do dia a dia: imagine uma receita de bolo onde cada ingrediente
# tem um peso padrao. Voce junta duas partes da massa (`bInsulin` e
# `aInsulin`), conta quantas unidades de cada ingrediente entraram, soma o
# peso total estimado e compara com o peso oficial da receita pronta para ver
# a diferenca percentual.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Cabecalho e variaveis de sequencia:
# - `# python3.11` e `# coding: utf-8`: comentarios iniciais indicando a
#   versao do interpretador Python e a codificacao de caracteres UTF-8 do
#   arquivo.
# - `preproInsulin = "..." \` seguida de `"..."`: cria a variavel
#   `preproInsulin` com o operador `=` guardando a string completa da
#   pre-proinsulina. A barra invertida `\` no fim da linha permite quebrar
#   uma linha longa em duas para manter legibilidade proxima ao padrao PEP 8.
# - `lsInsulin`, `bInsulin`, `aInsulin`, `cInsulin`: variaveis de string
#   (`str`) que armazenam cada segmento da sequencia da insulina humana.
# - `insulin = bInsulin + aInsulin`: usa o operador `+` com strings para
#   concatenar (juntar) `bInsulin` e `aInsulin` em uma unica string na
#   variavel `insulin`.
#
# --- Impressao no console com `print()`:
# - `print("The sequence of human preproinsulin:")`: exibe um titulo em
#   texto usando a funcao pronta `print(...)`.
# - `print(preproInsulin)`: exibe o conteudo guardado em `preproInsulin`.
# - `print("The sequence of human insulin, chain a: " + aInsulin)`: concatena
#   o texto fixo com `aInsulin` usando `+` e exibe o resultado na tela.
#
# --- Calculo do peso molecular e percentual de erro:
# - `aaWeights = { ... }`: cria um dicionario (`dict`) mapeando cada letra
#   de aminoacido (`'A'`, `'C'`, ...) para seu peso numerico decimal (`float`).
# - `aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in [...]})`:
#   usa uma dictionary comprehension (`{chave: valor for x in lista}`) com
#   colchetes `[...]` para a lista de aminoacidos. `.upper()` converte
#   `insulin` para maiusculas, `.count(x)` conta quantas vezes a letra `x`
#   aparece, e `float(...)` converte essa contagem para numero decimal.
# - `molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in [...]}.values())`:
#   multiplica a contagem de cada aminoacido pelo peso correspondente, pega os
#   valores com `.values()` e usa `sum(...)` para somar todos os pesos.
# - `print("The rough molecular weight of insulin: " + str(molecularWeightInsulin))`:
#   converte o numero `molecularWeightInsulin` para texto com `str(...)` (type
#   casting) para poder concatenar com `+` e imprimir no console.
# - `molecularWeightInsulinActual = 5807.63`: atribui o valor de referencia
#   `5807.63` (`float`) a uma variavel.
# - `print("Error percentage: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))`:
#   calcula a diferenca relativa em percentual usando os parenteses `(...)` para
#   definir a ordem das operacoes matematicas (`-`, `/`, `*`), converte o
#   resultado para `str(...)` e imprime na tela.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `if` / `else`: estruturas condicionais para testar condicoes e escolher
#   caminhos.
# - `for` (como instrucao de bloco): aqui o `for` aparece dentro de
#   compreensoes de dicionario, nao como bloco `for ...:` separado.
# - indentacao (recuo de bloco): todas as instrucoes principais ficam no
#   nivel inicial (sem recuo), pois nao ha blocos `if`, `for` ou `def`
#   multilineares aqui.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: as strings das sequencias entram nas variaveis
#    `preproInsulin`, `lsInsulin`, `bInsulin`, `aInsulin` e `cInsulin`, e os
#    pesos dos aminoacidos entram no dicionario `aaWeights`.
# 2) O que muda no meio do caminho: `bInsulin` e `aInsulin` sao concatenados
#    em `insulin`. Em seguida, `insulin.upper().count(x)` conta cada
#    aminoacido como `float`, cada contagem e multiplicada pelo peso em
#    `aaWeights`, e `sum(...)` acumula o peso total (`molecularWeightInsulin`).
#    Depois, subtrai-se `molecularWeightInsulinActual`, divide-se por ele e
#    multiplica-se por `100` para obter o percentual de erro, convertendo
#    numeros para `str` antes de concatenar com `+`.
# 3) O que sai como resultado: cada `print(...)` envia as linhas de texto e
#    os resultados numericos convertidos para a saida padrao (terminal).


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer `str(...)` ao concatenar numero com texto usando `+`: fazer
#   `"Peso: " + molecularWeightInsulin` sem `str(...)` gera `TypeError`.
# - Esquecer a barra invertida `\` ao quebrar uma string longa em duas linhas:
#   sem `\` (ou sem parenteses envolvendo a expressao), o Python gera
#   `SyntaxError`.
# - Errar a ordem dos parenteses na formula do percentual de erro: sem os
#   parenteses em `(molecularWeightInsulin - molecularWeightInsulinActual)`,
#   a divisao ocorreria antes da subtracao.
# - Sensibilidade a maiusculas e minusculas nas chaves de `aaWeights`: as
#   chaves em `aaWeights` estao em maiusculas (`'A'`, `'C'`, ...), por isso
#   `insulin.upper()` e usado antes de `.count(x)`.
# - Confundir o peso aproximado (`6696.42`) com o valor de referencia
#   (`5807.63`): o calculo do laboratorio soma os residuos sem descontar o
#   processamento pos-traducional e as ligacoes dissulfeto.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar este script no terminal com `python3 string-insulin.py`, a
# saida exibira as sequencias impressas, o peso aproximado calculado e o
# percentual de erro:
#
# The sequence of human preproinsulin:
# malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn
# The sequence of human insulin, chain a: giveqcctsicslyqlenycn
# The rough molecular weight of insulin: 6696.42
# Error percentage: 15.303833060990444


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: stores human preproinsulin and insulin chain
# sequences in string variables (`str`), joins `bInsulin` and `aInsulin` into
# `insulin`, prints sequences to the console with `print()`, counts each
# amino acid in `insulin`, computes an approximate molecular weight by summing
# count times weight for each amino acid, and calculates the error percentage
# against the accepted reference weight (`5807.63`).
#
# Everyday analogy: think of a recipe where each ingredient has a known weight.
# You combine two parts of the mix (`bInsulin` and `aInsulin`), count how many
# units of each ingredient are present, add up the estimated total weight, and
# compare it against the accepted reference weight to find the percentage
# error.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python when running the code and exists only for human notes.
#
# --- Header and sequence variables:
# - `# python3.11` and `# coding: utf-8`: header comments noting the Python
#   version and UTF-8 file encoding.
# - `preproInsulin = "..." \` followed by `"..."`: creates `preproInsulin`
#   using assignment `=` to store the full preproinsulin string. The
#   trailing backslash `\` splits a long line across two lines to keep line
#   length closer to PEP 8 style guidelines.
# - `lsInsulin`, `bInsulin`, `aInsulin`, `cInsulin`: string variables (`str`)
#   storing each segment of the human insulin sequence.
# - `insulin = bInsulin + aInsulin`: uses `+` on strings to concatenate
#   (join) `bInsulin` and `aInsulin` into one string stored in `insulin`.
#
# --- Printing to the console with `print()`:
# - `print("The sequence of human preproinsulin:")`: prints a text label
#   using the built-in `print(...)` function.
# - `print(preproInsulin)`: prints the string stored in `preproInsulin`.
# - `print("The sequence of human insulin, chain a: " + aInsulin)`:
#   concatenates the text prefix with `aInsulin` using `+` and prints the
#   result to the screen.
#
# --- Molecular weight and error percentage calculation:
# - `aaWeights = { ... }`: creates a dictionary (`dict`) mapping each amino
#   acid letter (`'A'`, `'C'`, ...) to its decimal weight (`float`).
# - `aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in [...]})`:
#   uses a dictionary comprehension (`{key: value for x in list}`) with square
#   brackets `[...]` for the amino acid list. `.upper()` uppercases
#   `insulin`, `.count(x)` counts occurrences of `x`, and `float(...)` casts
#   the count to a floating-point number.
# - `molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in [...]}.values())`:
#   multiplies each amino acid count by its weight, extracts `.values()`, and
#   uses `sum(...)` to add them into `molecularWeightInsulin`.
# - `print("The rough molecular weight of insulin: " + str(molecularWeightInsulin))`:
#   converts `molecularWeightInsulin` to a string via `str(...)` (type
#   casting) so it can be concatenated with `+` and printed.
# - `molecularWeightInsulinActual = 5807.63`: assigns the reference value
#   `5807.63` (`float`) to a variable.
# - `print("Error percentage: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))`:
#   computes relative error in percent using parentheses `(...)` to control
#   operator precedence (`-`, `/`, `*`), casts the result with `str(...)`, and
#   prints it.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.
# - `if` / `else`: conditional statements used to test conditions and choose
#   branches.
# - standalone `for` block: `for` appears inside dictionary comprehensions
#   here rather than as a separate block statement.
# - block indentation: top-level statements have no leading spaces because no
#   multi-line `if`, `for`, or `def` blocks are used here.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: sequence strings enter `preproInsulin`, `lsInsulin`,
#    `bInsulin`, `aInsulin`, and `cInsulin`, and amino acid weights enter the
#    `aaWeights` dictionary.
# 2) What changes along the way: `bInsulin` and `aInsulin` are joined into
#    `insulin`. Next, `insulin.upper().count(x)` counts each amino acid as a
#    `float`, each count is multiplied by its weight in `aaWeights`, and
#    `sum(...)` totals the weight into `molecularWeightInsulin`. Then it
#    subtracts `molecularWeightInsulinActual`, divides by that actual value,
#    and multiplies by `100` for error percentage, casting numbers with
#    `str(...)` before concatenating with `+`.
# 3) What comes out as result: each `print(...)` writes the text and
#    string-converted numeric results to standard output (terminal).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting `str(...)` when concatenating a number and string with `+`:
#   writing `"Weight: " + molecularWeightInsulin` without `str(...)` raises a
#   `TypeError`.
# - Forgetting the trailing backslash `\` when splitting a string literal
#   across lines: omitting `\` (or enclosing parentheses) raises a
#   `SyntaxError`.
# - Wrong parentheses in the error percentage formula: without parentheses
#   around `(molecularWeightInsulin - molecularWeightInsulinActual)`, division
#   happens before subtraction.
# - Case mismatch on `aaWeights` keys: keys in `aaWeights` are uppercase
#   (`'A'`, `'C'`, ...), so `insulin.upper()` is called before `.count(x)`.
# - Confusing the rough weight (`6696.42`) with the reference value
#   (`5807.63`): this rough sum does not account for post-translational
#   processing and disulfide bonds.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running this script in the terminal with `python3 string-insulin.py`
# prints the sequences, the rough molecular weight, and the error percentage:
#
# The sequence of human preproinsulin:
# malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn
# The sequence of human insulin, chain a: giveqcctsicslyqlenycn
# The rough molecular weight of insulin: 6696.42
# Error percentage: 15.303833060990444

# python3.11
# coding: utf-8

# Store the human preproinsulin sequence in a variable called preproinsulin:
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktr" \
"reaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"

# Store the remaining sequence elements of human insulin in variables:
lsInsulin = "malwmrllpllallalwgpdpaaa"
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulin = "giveqcctsicslyqlenycn"
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"

insulin = bInsulin + aInsulin

# Printing "the sequence of human insulin" to console using successive print() commands:
print("The sequence of human preproinsulin:")
print(preproInsulin)

# Printing to console using concatenated strings inside the print função (one-liner):
print("The sequence of human insulin, chain a: " + aInsulin)

# Calculating the molecular weight of insulin
# Creating a list of the amino acid (AA) weights
aaWeights = {'A': 89.09, 'C': 121.16, 'D': 133.10, 'E': 147.13, 'F': 165.19,
'G': 75.07, 'H': 155.16, 'I': 131.17, 'K': 146.19, 'L': 131.17, 'M': 149.21,
'N': 132.12, 'P': 115.13, 'Q': 146.15, 'R': 174.20, 'S': 105.09, 'T': 119.12,
'V': 117.15, 'W': 204.23, 'Y': 181.19}
# Count the number of each amino acids
aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in ['A', 'C',
'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T',
'V', 'W', 'Y']})
# Multiply the count by the weights
molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in
['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R',
'S', 'T', 'V', 'W', 'Y']}.values())
print("The rough molecular weight of insulin: " +
str(molecularWeightInsulin))

molecularWeightInsulinActual = 5807.63
print("Error percentage: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))