# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: cria uma lista chamada `myMixedTypeList` contendo
# valores de varios tipos diferentes (inteiros, decimal, booleano e textos) e
# usa um laco `for` para passar por cada elemento, descobrindo o tipo de dado
# de cada um e exibindo uma frase formatada na tela.
#
# Analogia do dia a dia: imagine uma caixa organizadora com varios objetos
# diferentes dentro (moedas inteiras, um peso decimal, um interruptor ligado,
# um bilhete e uma etiqueta com o numero 45 escrito). O laco `for` pega um
# objeto por vez, olha de que material ele e feito e anuncia isso em voz
# alta.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Linha 1: `myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]`
# - `myMixedTypeList`: nome da variavel que guarda a lista.
# - `=`: operador de atribuicao, que coloca a lista criada a direita dentro de
#   `myMixedTypeList`.
# - `[` e `]` (colchetes): criam uma lista (`list`), que e uma colecao
#   ordenada e mutavel de itens separados por virgula. Em Python, uma mesma
#   lista pode misturar tipos diferentes.
# - Itens da lista:
#   * `45` e `290578`: numeros inteiros (`int`), sem parte decimal.
#   * `1.02`: numero decimal (`float`), escrito com ponto `.`.
#   * `True`: valor booleano (`bool`), que representa verdadeiro. (Na traducao
#     do laboratorio apareceu `verdadeiro`, mas no codigo Python valido deve ser
#     `True` com inicial maiuscula.)
#   * `"My dog is on the bed."`: texto (`str` / string) entre aspas duplas.
#   * `"45"`: texto (`str` / string) entre aspas duplas. Mesmo tendo os
#     digitos `4` e `5`, por estar entre aspas e um texto, nao um numero
#     inteiro.
#
# --- Linha 2: `for item in myMixedTypeList:`
# - `for`: palavra-chave que inicia um laco de repeticao (`for` loop) para
#   percorrer cada item de uma colecao, um por vez.
# - `item`: nome de variavel temporaria escolhido aqui para representar o
#   elemento atual da lista em cada volta do laco.
# - `in`: palavra-chave que liga a variavel `item` a colecao
#   `myMixedTypeList` ("para cada `item` dentro de `myMixedTypeList`").
# - `:` (dois-pontos): encerra o cabecalho do `for` e avisa que o bloco de
#   codigo que pertence ao laco vem logo abaixo, recuado.
#
# --- Linha 3: `    print("{} is of the dados type {}".format(item,type(item)))`
# - Indentacao (4 espacos no inicio da linha): em Python, os espacos no
#   comeco da linha definem que essa linha faz parte do corpo do `for` e vai
#   repetir para cada item da lista.
# - `print(...)`: funcao pronta do Python que exibe a frase na tela.
# - `"{} is of the dados type {}"`: string de modelo com dois pares de
#   chaves `{}` que funcionam como espacos reservados (placeholders). Mantem
#   `dados` conforme o texto do exercicio.
# - `.format(item,type(item))`: metodo de string que preenche o primeiro `{}`
#   com o valor atual de `item` e o segundo `{}` com o retorno de `type(item)`
#   (que identifica o tipo de dado de `item`, como `<class 'int'>`).
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `if`: estrutura condicional usada para testar uma condicao e decidir se um
#   bloco roda ou nao.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: a lista `myMixedTypeList` entra com seis valores de tipos
#    `int`, `float`, `bool` e `str`.
# 2) O que muda no meio do caminho: a cada repeticao do `for`, o proximo
#    elemento da lista e colocado em `item`. `type(item)` inspeciona o tipo do
#    `item` atual, e `.format(item,type(item))` insere o valor e o tipo nos
#    espacos `{}` da frase.
# 3) O que sai como resultado: a cada volta do laco, `print(...)` envia uma
#    linha com o valor e o tipo para a saida do terminal, totalizando seis
#    linhas ao final.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Usar `verdadeiro` em vez de `True`: escrever `verdadeiro` sem aspas faz o
#   Python procurar uma variavel com esse nome e gerar `NameError`. Em Python,
#   o booleano e `True`.
# - Confundir `45` com `"45"`: `45` sem aspas e `int` (numero), enquanto `"45"`
#   com aspas e `str` (texto). Na saida, ambos mostram `45`, mas o tipo muda.
# - Errar a indentacao: se esquecer os espacos antes do `print(...)`, o Python
#   levanta `IndentationError`. Se indentar linhas que nao deveriam repetir,
#   elas entram no laco sem querer.
# - Esquecer os dois-pontos `:` no fim de `for item in myMixedTypeList:`: causa
#   `SyntaxError`.
# - Trocar a ordem dos argumentos no `.format(item,type(item))`: o primeiro
#   `{}` recebe `item` e o segundo `{}` recebe `type(item)`; inverter a ordem
#   inverte o que aparece na frase.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao rodar este script com `python3 categorize-values.py`, o laco executa 6
# vezes e exibe na tela:
#
# 45 is of the dados type <class 'int'>
# 290578 is of the dados type <class 'int'>
# 1.02 is of the dados type <class 'float'>
# True is of the dados type <class 'bool'>
# My dog is on the bed. is of the dados type <class 'str'>
# 45 is of the dados type <class 'str'>


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: creates a list named `myMixedTypeList` holding values
# of several different types (integers, a float, a boolean, and strings) and
# uses a `for` loop to go through each item, check its data type, and print a
# formatted sentence to the screen.
#
# Everyday analogy: imagine a storage box holding different items (whole
# coins, a decimal weight, a switched-on toggle, a note, and a tag with 45
# written on it). The `for` loop picks one item at a time, checks what kind
# of item it is, and reads it out loud.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python when running the code and exists only for human notes.
#
# --- Line 1: `myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]`
# - `myMixedTypeList`: variable name storing the list.
# - `=`: assignment operator, storing the list on the right into
#   `myMixedTypeList`.
# - `[` and `]` (square brackets): create a list (`list`), which is an
#   ordered, mutable collection of comma-separated items. Python lists can
#   hold mixed data types in the same list.
# - List items:
#   * `45` and `290578`: integer numbers (`int`), with no decimal point.
#   * `1.02`: floating-point number (`float`), written with a dot `.`.
#   * `True`: boolean value (`bool`) representing true. (The translated lab
#     text wrote `verdadeiro`, but valid Python code uses capitalized `True`.)
#   * `"My dog is on the bed."`: text (`str` / string) inside double quotes.
#   * `"45"`: text (`str` / string) inside double quotes. Even with digits `4`
#     and `5`, quotes make it a string rather than an integer.
#
# --- Line 2: `for item in myMixedTypeList:`
# - `for`: keyword that starts a loop (`for` loop) to iterate over items in a
#   collection one by one.
# - `item`: temporary loop variable name chosen here to hold the current item
#   on each pass.
# - `in`: keyword connecting `item` to `myMixedTypeList` ("for each `item` in
#   `myMixedTypeList`").
# - `:` (colon): ends the `for` header and signals that the indented code
#   block belonging to the loop starts on the next line.
#
# --- Line 3: `    print("{} is of the dados type {}".format(item,type(item)))`
# - Indentation (4 leading spaces): in Python, leading spaces group lines
#   into a block, showing that this `print` call is inside the `for` loop and
#   runs once per item.
# - `print(...)`: built-in Python function that outputs text to the screen.
# - `"{} is of the dados type {}"`: template string with two `{}`
#   placeholders. Keeps `dados` to match the exercise text.
# - `.format(item,type(item))`: string method that fills the first `{}` with
#   the current `item` and the second `{}` with `type(item)` (which returns
#   the data type of `item`, such as `<class 'int'>`).
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send a value back to the
#   caller.
# - `if`: conditional statement used to test a condition and decide whether a
#   block runs.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: the list `myMixedTypeList` provides six values of types
#    `int`, `float`, `bool`, and `str`.
# 2) What changes along the way: on each loop iteration, the next element
#    from the list is assigned to `item`. `type(item)` inspects the type of
#    that current `item`, and `.format(item,type(item))` places both the value
#    and type into the `{}` slots.
# 3) What comes out as result: on each iteration, `print(...)` writes a line
#    with the value and its type to terminal output, producing six lines in
#    total.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Using `verdadeiro` instead of `True`: unquoted `verdadeiro` makes Python
#   look for a variable with that name and raise `NameError`. In Python, the
#   boolean literal is `True`.
# - Confusing `45` with `"45"`: unquoted `45` is an `int` (number), while
#   quoted `"45"` is a `str` (text). Both print as `45`, but their types
#   differ.
# - Getting indentation wrong: missing leading spaces before `print(...)`
#   raises `IndentationError`, and over-indenting unrelated lines pulls them
#   into the loop.
# - Forgetting the colon `:` at the end of `for item in myMixedTypeList:`:
#   raises `SyntaxError`.
# - Swapping arguments in `.format(item,type(item))`: the first `{}` gets
#   `item` and the second `{}` gets `type(item)`; reversing them swaps the
#   values in the printed sentence.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running this script with `python3 categorize-values.py` runs the loop 6
# times and prints:
#
# 45 is of the dados type <class 'int'>
# 290578 is of the dados type <class 'int'>
# 1.02 is of the dados type <class 'float'>
# True is of the dados type <class 'bool'>
# My dog is on the bed. is of the dados type <class 'str'>
# 45 is of the dados type <class 'str'>

myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

for item in myMixedTypeList:
    print("{} is of the dados type {}".format(item,type(item)))