# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: monta as sequencias da insulina humana a partir
# das cadeias `bInsulin` e `aInsulin`, cria um dicionario `pKR` com valores de
# pKa dos aminoacidos que contribuem para a carga (`y`, `c`, `k`, `h`, `r`,
# `d`, `e`), conta quantas vezes cada um desses aminoacidos aparece em
# `insulin` e usa um loop `while` para calcular e imprimir a carga liquida
# (`netCharge`) da insulina variando `pH` de `0` ate `14`.
#
# Analogia do dia a dia: e como testar uma solucao com certos grupos
# carregados enquanto voce muda o pH da agua de 0 a 14, um passo de cada vez.
# A cada valor de pH, voce soma a contribuicao dos grupos positivos (`k`,
# `h`, `r`), subtrai a contribuicao dos grupos negativos (`y`, `c`, `d`, `e`)
# e anota o resultado na tela.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Variaveis de sequencia e dicionario `pKR`:
# - `preproInsulin`, `lsInsulin`, `bInsulin`, `aInsulin`, `cInsulin`:
#   variaveis de string (`str`) que guardam as sequencias da pre-proinsulina
#   e de seus segmentos usando o operador de atribuicao `=`.
# - `insulin = bInsulin + aInsulin`: concatena (junta) `bInsulin` e `aInsulin`
#   com o operador `+` e salva a insulina processada em `insulin`.
# - `pKR = {'y':10.07,'c': 8.18,'k':10.53,'h':6.00,'r':12.48,'d':3.65,'e':4.25}`:
#   cria um dicionario (`dict`) com chaves de texto (`'y'`, `'c'`, `'k'`,
#   `'h'`, `'r'`, `'d'`, `'e'`) ligadas aos seus valores numericos decimais
#   (`float`) de pKa.
#
# --- Contagem dos aminoacidos com `.count()` e compreensao:
# - `seqCount = ({x: float(insulin.count(x)) for x in ['y','c','k','h','r','d','e']})`:
#   percorre a lista entre colchetes `['y','c','k','h','r','d','e']` usando
#   uma dictionary comprehension (`{chave: valor for x in lista}`). Para cada
#   aminoacido `x`, `insulin.count(x)` conta quantas vezes `x` aparece em
#   `insulin` (em minusculas, como esta `insulin`), e `float(...)` converte
#   essa contagem para numero decimal (`float`).
#
# --- Loop `while` para calcular a carga liquida de pH 0 a 14:
# - `pH = 0`: cria a variavel `pH` e atribui o valor inicial `0`.
# - `while (pH <= 14):`: `while` inicia um loop condicional que repete o
#   bloco recuado enquanto a condicao `pH <= 14` (pH menor ou igual a 14) for
#   verdadeira. Os dois-pontos `:` iniciam o bloco indentado.
# - `    netCharge = ( ... )`: linha indentada (4 espacos) dentro do `while`
#   que calcula a carga liquida no `pH` atual. Usa parenteses `(...)` para
#   agrupar a expressao em varias linhas e `\` para quebrar linhas internas.
#   * `**`: operador de potenciacao (ex.: `10**pH` calcula 10 elevado a `pH`).
#   * `sum({ ... }.values())`: pega os valores calculados para cada letra e
#     soma tudo com `sum(...)`.
#   * Primeiro `sum(...)` (com `+`): soma a contribuicao dos residuos
#     `['k','h','r']`.
#   * Segundo `sum(...)` (com `-`): subtrai a contribuicao dos residuos
#     `['y','c','d','e']`.
# - `    print('{0:.2f}'.format(pH), netCharge)`: tambem indentada com 4
#   espacos dentro do `while`. `'{0:.2f}'.format(pH)` formata `pH` com duas
#   casas decimais (ex.: `0.00`), e `print(...)` exibe esse valor formatado
#   junto com `netCharge` no console.
# - `    pH +=1`: tambem indentada com 4 espacos dentro do `while`. Soma `1` a
#   `pH` (`pH = pH + 1`) a cada repeticao para o loop avancar ate passar de
#   `14`.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `if` / `else`: estruturas condicionais para testar condicoes e escolher
#   caminhos alternativos (aqui a repeticao e controlada diretamente pelo
#   `while`).
# - `for` (como instrucao de bloco): aqui `for` aparece dentro das
#   compreensoes de dicionario, nao como bloco `for ...:` separado.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: as cadeias `bInsulin` e `aInsulin` formam `insulin`; os
#    valores de pKa entram em `pKR`; e `pH` comeca em `0`.
# 2) O que muda no meio do caminho: `seqCount` guarda a contagem em `float`
#    de cada aminoacido relevante em `insulin`. A cada volta do `while`, a
#    formula usa o `pH` atual, `seqCount` e `pKR` para calcular `netCharge`,
#    imprime `pH` formatado e `netCharge`, e `pH += 1` aumenta `pH` em `1`
#    ate `pH` chegar a `15` (quando `15 <= 14` e falso e o loop encerra).
# 3) O que sai como resultado: o `print(...)` imprime 15 linhas no terminal,
#    uma para cada valor inteiro de `pH` de `0.00` a `14.00`, com a
#    respectiva `netCharge`.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer `pH +=1` dentro do `while`: se `pH` nao aumentar, `pH <= 14`
#   continua verdadeiro para sempre e cria um loop infinito.
# - Errar a indentacao dentro do `while`: se `pH +=1` ficar fora do `while`
#   (sem recuo), ele nunca atualiza dentro do loop; se algum comando tiver
#   recuo inconsistente, o Python gera `IndentationError`.
# - Sensibilidade a maiusculas e minusculas em `.count(...)`: como `insulin`
#   esta em letras minusculas, `insulin.count("Y")` daria `0`, enquanto
#   `insulin.count("y")` conta os `'y'` minusculos.
# - Confundir `**` com `^`: em Python, potenciacao e `**`, nao `^`.
# - Esquecer virgulas ou aspas no dicionario `pKR`: falta de virgula ou aspas
#   em chaves gera `SyntaxError` ou `NameError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar este arquivo no terminal com `python3 net-charge.py`, o
# programa percorre `pH` de `0` a `14` e imprime linhas nesse formato:
#
# 0.00 7.807559721444835
# 1.00 7.775313984826992
# ...
# 14.00 -10.973432198206466


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: builds the human insulin sequence from `bInsulin` and
# `aInsulin`, creates a `pKR` dictionary holding pKa values for the
# charge-contributing amino acids (`y`, `c`, `k`, `h`, `r`, `d`, `e`), counts
# how often each of those amino acids appears in `insulin`, and uses a `while`
# loop to compute and print insulin's net charge (`netCharge`) from `pH` `0`
# through `14`.
#
# Everyday analogy: think of testing a solution with chargeable groups while
# stepping the pH from 0 to 14 one step at a time. At each pH value, you add
# up the positive-group contribution (`k`, `h`, `r`), subtract the
# negative-group contribution (`y`, `c`, `d`, `e`), and print the resulting
# net charge.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python when running the code and exists only for human notes.
#
# --- Sequence variables and `pKR` dictionary:
# - `preproInsulin`, `lsInsulin`, `bInsulin`, `aInsulin`, `cInsulin`:
#   string variables (`str`) storing the preproinsulin and segment sequences
#   via the assignment operator `=`.
# - `insulin = bInsulin + aInsulin`: concatenates (joins) `bInsulin` and
#   `aInsulin` with `+` and stores the resulting insulin string in `insulin`.
# - `pKR = {'y':10.07,'c': 8.18,'k':10.53,'h':6.00,'r':12.48,'d':3.65,'e':4.25}`:
#   creates a dictionary (`dict`) with string keys (`'y'`, `'c'`, `'k'`,
#   `'h'`, `'r'`, `'d'`, `'e'`) mapped to floating-point (`float`) pKa values.
#
# --- Counting amino acids with `.count()` and comprehension:
# - `seqCount = ({x: float(insulin.count(x)) for x in ['y','c','k','h','r','d','e']})`:
#   iterates over the list in square brackets `['y','c','k','h','r','d','e']`
#   inside a dictionary comprehension (`{key: value for x in list}`). For each
#   amino acid `x`, `insulin.count(x)` counts occurrences in `insulin`
#   (lowercase), and `float(...)` casts that count to a floating-point number
#   (`float`).
#
# --- `while` loop computing net charge from pH 0 to 14:
# - `pH = 0`: creates the `pH` variable and initializes it to `0`.
# - `while (pH <= 14):`: `while` starts a conditional loop that repeats the
#   indented block while `pH <= 14` (pH less than or equal to 14) is true.
#   The colon `:` starts the indented block.
# - `    netCharge = ( ... )`: indented 4 spaces inside `while`, computing
#   net charge at the current `pH`. Parentheses `(...)` wrap the multi-line
#   expression, and `\` continues lines inside it.
#   * `**`: exponentiation operator (for example, `10**pH` means 10 raised to
#     the power of `pH`).
#   * `sum({ ... }.values())`: takes the computed values per residue and sums
#     them with `sum(...)`.
#   * First `sum(...)` (with `+`): adds the contribution from `['k','h','r']`.
#   * Second `sum(...)` (with `-`): subtracts the contribution from
#     `['y','c','d','e']`.
# - `    print('{0:.2f}'.format(pH), netCharge)`: also indented 4 spaces
#   inside `while`. `'{0:.2f}'.format(pH)` formats `pH` with two decimal
#   places (such as `0.00`), and `print(...)` outputs it alongside
#   `netCharge`.
# - `    pH +=1`: also indented 4 spaces inside `while`. Increments `pH` by
#   `1` (`pH = pH + 1`) on each pass so the loop advances past `14`.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.
# - `if` / `else`: conditional statements used to test conditions and choose
#   branches (looping here is driven directly by `while`).
# - standalone `for` block: `for` appears inside dictionary comprehensions
#   here rather than as a separate block statement.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `bInsulin` and `aInsulin` combine into `insulin`; pKa
#    values enter `pKR`; and `pH` starts at `0`.
# 2) What changes along the way: `seqCount` stores each relevant amino acid's
#    count as a `float` from `insulin`. On each `while` iteration, the
#    formula uses current `pH`, `seqCount`, and `pKR` to compute `netCharge`,
#    prints formatted `pH` and `netCharge`, and `pH += 1` increments `pH` by
#    `1` until `pH` reaches `15` (making `15 <= 14` false and ending the loop).
# 3) What comes out as result: `print(...)` writes 15 lines to standard output
#    (terminal), one for each integer `pH` from `0.00` to `14.00`, paired
#    with its `netCharge`.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting `pH +=1` inside `while`: if `pH` never increases, `pH <= 14`
#   stays true forever and creates an infinite loop.
# - Indentation mistakes inside `while`: leaving `pH +=1` unindented outside
#   `while` prevents it from advancing inside the loop, while inconsistent
#   spacing raises `IndentationError`.
# - Case sensitivity in `.count(...)`: because `insulin` is lowercase,
#   `insulin.count("Y")` returns `0`, whereas `insulin.count("y")` counts
#   lowercase `'y'`.
# - Confusing `**` with `^`: exponentiation in Python is `**`, not `^`.
# - Missing commas or quotes in `pKR`: omitting a comma or quotes around
#   keys raises `SyntaxError` or `NameError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running this script in the terminal with `python3 net-charge.py` steps
# `pH` from `0` through `14` and prints lines in this form:
#
# 0.00 7.807559721444835
# 1.00 7.775313984826992
# ...
# 14.00 -10.973432198206466

# Python3.11  
# Coding: utf-8  
# Store the human preproinsulin sequence in a variable called preproinsulin:  
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"  
# Store the remaining sequence elements of human insulin in variables:  
lsInsulin = "malwmrllpllallalwgpdpaaa"  
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"  
aInsulin = "giveqcctsicslyqlenycn"  
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"  
insulin = bInsulin + aInsulin

pKR = {'y':10.07,'c': 8.18,'k':10.53,'h':6.00,'r':12.48,'d':3.65,'e':4.25}

seqCount = ({x: float(insulin.count(x)) for x in ['y','c','k','h','r','d','e']})

pH = 0
while (pH <= 14):
    netCharge = (
        +(sum({x: ((seqCount[x]*(10**pKR[x]))/((10**pH)+(10**pKR[x]))) \
        for x in ['k','h','r']}.values()))
        -(sum({x: ((seqCount[x]*(10**pH))/((10**pH)+(10**pKR[x]))) \
        for x in ['y','c','d','e']}.values())))
    print('{0:.2f}'.format(pH), netCharge)
    pH +=1