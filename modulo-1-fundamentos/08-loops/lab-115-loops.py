# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: apresenta dois tipos de repeticao em Python (loops).
# Na primeira parte (jogo "Guess the Number"), o programa sorteia um numero de
# 1 a 10 e usa um loop `while` para repetir perguntas ao usuario ate ele
# acertar. Na segunda parte, o programa usa um loop `for` com `range(0, 11)`
# para contar de 0 ate 10 na tela.
#
# Analogia do dia a dia:
# - Loop `while`: e como tentar abrir um cadeado girando o segredo ate ele
#   abrir. Voce repete a tentativa enquanto ainda nao acertou.
# - Loop `for` com `range(0, 11)`: e como ler os numeros de 0 a 10 em voz
#   alta, um por vez, sabendo exatamente onde comeca e onde para.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de rodar e serve apenas para leitura humana.
#
# --- Parte 1: Jogo com loop `while`
# - `import random`: importa o modulo padrao `random`, que traz funcoes para
#   gerar numeros e escolhas aleatorias.
# - `print("Welcome to Guess the Number!")` e
#   `print("The rules are simple. I will think of a number, and you will try to guess it.")`:
#   exibem as boas-vindas e as regras usando a funcao `print(...)` e strings
#   entre aspas duplas `"..."`.
# - `number = random.randint(1,10)`: `random.randint(1,10)` sorteia um
#   numero inteiro (`int`) entre `1` e `10`, incluindo ambos os extremos, e o
#   operador `=` guarda esse numero na variavel `number`.
# - `isGuessRight = False`: cria a variavel booleana `isGuessRight` com
#   `False` para indicar que o usuario ainda nao acertou. (Na traducao do
#   laboratorio apareceu `falso`, mas no codigo Python valido deve ser `False`.)
# - `while isGuessRight != True:`: `while` inicia um loop condicional que
#   repete o bloco recuado enquanto a condicao for verdadeira. `!=` significa
#   "diferente de". Enquanto `isGuessRight` for diferente de `True`, o loop
#   continua. Os dois-pontos `:` abrem o bloco recuado.
# - `    guess = input("Guess a number between 1 and 10: ")`: recuada com 4
#   espacos (indentacao), mostra a mensagem, pausa e le o palpite digitado
#   como string (`str`) na variavel `guess`.
# - `    if int(guess) == number:`: `if` testa se a condicao e verdadeira.
#   `int(guess)` converte o texto digitado em inteiro (`int`) para comparar
#   com `number` usando `==` (igual a).
# - `        print("You guessed {}. That is correct! You win!".format(guess))`:
#   recuada mais 4 espacos (dentro do `if`), formata e exibe a mensagem de
#   vitoria usando `{}` e `.format(guess)`.
# - `        isGuessRight = True`: muda `isGuessRight` para `True` (em vez de
#   `verdadeiro` da traducao), fazendo com que `isGuessRight != True` passe a
#   ser falso na proxima verificacao do `while` e o loop encerre.
# - `    else:`: define o bloco alternativo caso o palpite nao seja igual a
#   `number`.
# - `        print("You guessed {}. Sorry, that isn't it. Try again.".format(guess))`:
#   informa que o palpite errou e deixa o `while` repetir.
#
# --- Parte 2: Contagem com loop `for`
# - `print("Count to 10!")`: exibe o titulo da contagem.
# - `for x in range(0, 11):`: `for ... in` percorre uma sequencia.
#   `range(0, 11)` gera numeros inteiros comecando em `0` e parando antes de
#   `11` (ou seja, `0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10`). A cada passo, `x`
#   recebe o proximo numero da sequencia.
# - `    print(x)`: indentada com 4 espacos dentro do `for`, exibe o valor
#   atual de `x` a cada repeticao.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `[...]`: colchetes, comuns para criar listas ou acessar indices.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o modulo `random` entra via `import random`, o numero
#    secreto entra em `number` via `random.randint(1,10)`, os palpites do
#    usuario entram via `input(...)` como `str` em `guess`, e a faixa de `0`
#    ate `10` entra via `range(0, 11)` no loop `for`.
# 2) O que muda no meio do caminho: no `while`, `guess` (texto) e
#    convertido para `int` com `int(guess)` para comparar com `number`. Quando
#    acerta, `isGuessRight` muda de `False` para `True`, encerrando o loop.
#    No `for`, `x` muda de valor a cada passo (`0`, `1`, ..., `10`).
# 3) O que sai como resultado: cada `print(...)` envia mensagens de status ou
#    numeros da contagem para a saida padrao (terminal).


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Usar `falso` ou `verdadeiro` no codigo: a traducao do texto mostrou
#   `falso` e `verdadeiro`, mas em Python os booleanos sao `False` e `True`
#   (com inicial maiuscula). Usar palavras em portugues gera `NameError`.
# - Esquecer `int(guess)` na comparacao: `input(...)` devolve `str`. Se
#   comparar `"5" == 5` sem converter, da `False` mesmo que o usuario tenha
#   digitado `5`. Se o usuario digitar letras como `"abc"`, `int(guess)` gera
#   `ValueError`.
# - Achar que `range(0, 11)` inclui o `11`: o limite final do `range` e
#   exclusivo, entao `range(0, 11)` para no `10`.
# - Criar loop infinito no `while`: se `isGuessRight` nunca virar `True` (ou
#   se a condicao nunca ficar falsa), o `while` repete para sempre.
# - Errar a indentacao: linhas fora do recuo certo geram `IndentationError`
#   ou ficam fora do `while`, `if`, `else` ou `for`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Suponha que `number` seja `7`, o usuario chute `3` e depois `7`, e em
# seguida rode a contagem do `for`. A saida esperada na tela sera:
#
# Welcome to Guess the Number!
# The rules are simple. I will think of a number, and you will try to guess it.
# Guess a number between 1 and 10: 3
# You guessed 3. Sorry, that isn't it. Try again.
# Guess a number between 1 and 10: 7
# You guessed 7. That is correct! You win!
# Count to 10!
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: introduces two loop constructs in Python. In the first
# part ("Guess the Number" game), the program picks a random integer from 1 to
# 10 and uses a `while` loop to keep prompting the user until they guess it.
# In the second part, it uses a `for` loop with `range(0, 11)` to count from
# 0 to 10 on the screen.
#
# Everyday analogy:
# - `while` loop: like trying combinations on a lock until it opens. You
#   repeat the attempt while the condition is not met yet.
# - `for` loop with `range(0, 11)`: like counting numbers from 0 to 10 out
#   loud one by one with a clear start and stop point.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human reading.
#
# --- Part 1: Game with `while` loop
# - `import random`: imports the built-in `random` module, which provides
#   functions for random numbers and choices.
# - `print("Welcome to Guess the Number!")` and
#   `print("The rules are simple. I will think of a number, and you will try to guess it.")`:
#   display the welcome message and rules using `print(...)` and double-quoted
#   strings `"..."`.
# - `number = random.randint(1,10)`: `random.randint(1,10)` picks a random
#   integer (`int`) between `1` and `10` inclusive, and `=` assigns it to
#   `number`.
# - `isGuessRight = False`: creates the boolean variable `isGuessRight` set
#   to `False` to track that the user has not guessed right yet. (The lab
#   translation showed `falso`, but valid Python code uses `False`.)
# - `while isGuessRight != True:`: `while` starts a conditional loop that
#   repeats the indented block while its condition is true. `!=` means "not
#   equal to". While `isGuessRight` is not equal to `True`, the loop keeps
#   running. The colon `:` starts the indented block.
# - `    guess = input("Guess a number between 1 and 10: ")`: indented with 4
#   spaces, displays the prompt, pauses, and stores the typed text (`str`) in
#   `guess`.
# - `    if int(guess) == number:`: `if` tests whether the condition is true.
#   `int(guess)` converts the typed string into an integer (`int`) so `==`
#   (equality check) can compare it against `number`.
# - `        print("You guessed {}. That is correct! You win!".format(guess))`:
#   indented 4 more spaces (inside `if`), formats and prints the win message
#   using `{}` and `.format(guess)`.
# - `        isGuessRight = True`: sets `isGuessRight` to `True` (instead of
#   the translated `verdadeiro`), making `isGuessRight != True` false on the
#   next check so the `while` loop exits.
# - `    else:`: defines the branch that runs when the guess does not match
#   `number`.
# - `        print("You guessed {}. Sorry, that isn't it. Try again.".format(guess))`:
#   tells the user the guess was wrong and lets the `while` loop repeat.
#
# --- Part 2: Counting with `for` loop
# - `print("Count to 10!")`: prints the header for the counting section.
# - `for x in range(0, 11):`: `for ... in` iterates over a sequence.
#   `range(0, 11)` generates integers starting at `0` and stopping before
#   `11` (`0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10`). On each step, `x` takes the
#   next number.
# - `    print(x)`: indented 4 spaces inside `for`, prints the current value
#   of `x` on each iteration.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.
# - `[...]`: square brackets, commonly used to create lists or access indexes.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: the `random` module enters via `import random`, the secret
#    number enters `number` via `random.randint(1,10)`, user guesses enter via
#    `input(...)` as `str` into `guess`, and the range `0` through `10` enters
#    via `range(0, 11)` in the `for` loop.
# 2) What changes along the way: in `while`, `guess` (text) is converted to
#    `int` via `int(guess)` to compare with `number`. On a right guess,
#    `isGuessRight` flips from `False` to `True`, ending the loop. In `for`,
#    `x` updates on each step (`0`, `1`, ..., `10`).
# 3) What comes out as result: each `print(...)` sends feedback messages or
#    counted numbers to standard output (terminal).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Using `falso` or `verdadeiro` in code: the translation showed `falso` and
#   `verdadeiro`, but Python booleans are `False` and `True` (capitalized).
#   Translated words raise `NameError`.
# - Forgetting `int(guess)` in the comparison: `input(...)` returns `str`.
#   Comparing `"5" == 5` without conversion is `False`. Typing non-digits like
#   `"abc"` makes `int(guess)` raise `ValueError`.
# - Thinking `range(0, 11)` includes `11`: the stop value in `range` is
#   exclusive, so `range(0, 11)` stops at `10`.
# - Accidentally creating an infinite loop: if `isGuessRight` never becomes
#   `True` (or the `while` condition stays true forever), the loop never stops.
# - Indentation errors: wrong leading spaces raise `IndentationError` or place
#   lines outside the intended `while`, `if`, `else`, or `for` block.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Suppose `number` is `7`, the user guesses `3` then `7`, and then the `for`
# loop runs. The expected screen output will be:
#
# Welcome to Guess the Number!
# The rules are simple. I will think of a number, and you will try to guess it.
# Guess a number between 1 and 10: 3
# You guessed 3. Sorry, that isn't it. Try again.
# Guess a number between 1 and 10: 7
# You guessed 7. That is correct! You win!
# Count to 10!
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10

import random

print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

number = random.randint(1,10)
isGuessRight = False

while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")
    if int(guess) == number:
        print("You guessed {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guessed {}. Sorry, that isn't it. Try again.".format(guess))

print("Count to 10!")

for x in range(0, 11):
    print(x)