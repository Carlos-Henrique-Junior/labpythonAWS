# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: demonstra tres estruturas de colecao em Python.
# Primeiro cria uma lista de frutas (`myFruitList`), exibe seu conteudo e tipo
# (`list`), acessa cada item pela posicao (comecando em 0) e troca o terceiro
# item de `"cherry"` para `"orange"`. Depois cria uma tupla (`myFinalAnswerTuple`),
# que funciona como uma lista, mas e imutavel (nao pode ser alterada apos
# criada), e acessa seus itens por posicao. Por fim, cria um dicionario
# (`myFavoriteFruitDictionary`) ligando nomes a frutas favoritas e acessa cada
# fruta usando o nome como chave.
#
# Analogia do dia a dia:
# - Lista: uma prateleira numerada (0, 1, 2) onde voce pode tirar ou trocar
#   itens.
# - Tupla: uma lista lacrada em vidro, que voce pode ler na ordem, mas nao
#   troca os itens de lugar.
# - Dicionario: um fichario com etiquetas de nomes (como "Akua", "Saanvi",
#   "Paulo") onde cada nome aponta para uma informacao.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. O Python ignora tudo que vem depois de `#` na
# mesma linha e usa apenas para leitura humana.
#
# --- Exercicio 1: Lista (`list`)
# - `myFruitList = ["apple", "banana", "cherry"]`: `myFruitList` e o nome
#   da variavel, `=` atribui o valor, e `[...]` (colchetes) cria uma lista
#   ordenada separada por virgulas, contendo tres strings.
# - `print(myFruitList)`: exibe a lista na tela.
# - `print(type(myFruitList))`: `type(...)` retorna o tipo (`<class 'list'>`)
#   e `print(...)` exibe esse tipo.
# - `print(myFruitList[0])`, `print(myFruitList[1])`, `print(myFruitList[2])`:
#   colchetes apos o nome da lista acessam o item pelo indice (posicao). A
#   contagem comeca em `0` (`0` = primeiro, `1` = segundo, `2` = terceiro).
# - `myFruitList[2] = "orange"`: acessa a posicao `2` (`"cherry"`) e
#   substitui o valor por `"orange"`. Listas sao mutaveis.
# - `print(myFruitList)`: mostra a lista ja alterada.
#
# --- Exercicio 2: Tupla (`tuple`)
# - `myFinalAnswerTuple = ("apple", "banana", "pineapple")`: `(...)`
#   (parenteses) com itens separados por virgula cria uma tupla. Tuplas sao
#   imutaveis: nao permitem alterar, adicionar ou remover elementos depois de
#   criadas.
# - `print(myFinalAnswerTuple)` e `print(type(myFinalAnswerTuple))`: exibem a
#   tupla e seu tipo (`<class 'tuple'>`).
# - `print(myFinalAnswerTuple[0])`, `print(myFinalAnswerTuple[1])`,
#   `print(myFinalAnswerTuple[2])`: leem cada item pela posicao (comecando
#   em `0`).
#
# --- Exercicio 3: Dicionario (`dict`)
# - `myFavoriteFruitDictionary = { ... }`: `{...}` (chaves) cria um
#   dicionario com pares `chave : valor`. Aqui as chaves sao `"Akua"`,
#   `"Saanvi"` e `"Paulo"` (strings), e os valores sao `"apple"`, `"banana"` e
#   `"pineapple"`.
# - `print(myFavoriteFruitDictionary)` e `print(type(myFavoriteFruitDictionary))`:
#   exibem o dicionario e seu tipo (`<class 'dict'>`).
# - `print(myFavoriteFruitDictionary["Akua"])` (e o mesmo para `"Saanvi"` e
#   `"Paulo"`): usa a chave entre colchetes para buscar o valor associado a
#   ela.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave para criar (definir) uma funcao nova.
# - `return`: palavra-chave para devolver um valor de dentro de uma funcao.
# - `for`: laco de repeticao para percorrer itens em uma sequencia.
# - `if`: condicao para executar um bloco apenas se algo for verdadeiro.
# - indentacao: recuo com espacos no inicio da linha para definir blocos de
#   codigo (aqui aparece dentro da definicao literal do dicionario apenas para
#   organizar visualmente; dentro do dicionario o Python agrupa ate `}`).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: strings literais (`"apple"`, `"banana"`, `"cherry"`,
#    `"orange"`, `"pineapple"` e os nomes das chaves) entram na montagem da
#    lista, da tupla e do dicionario. Indices numericos (`0`, `1`, `2`) e
#    chaves (`"Akua"`, `"Saanvi"`, `"Paulo"`) entram para consultar ou
#    atualizar dados.
# 2) O que muda no meio do caminho: `myFruitList[2] = "orange"` altera o
#    terceiro item da lista no lugar. Ja a tupla permanece intacta, e o
#    dicionario resolve cada chave para o valor correspondente.
# 3) O que sai como resultado: cada `print(...)` envia o conteudo ou o tipo
#    para o terminal, linha por linha, na ordem de execucao.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Achar que a primeira posicao e `1`: em Python, indices comecam em `0`. O
#   terceiro item e o indice `2`. Usar `myFruitList[3]` em uma lista de 3
#   itens causa `IndexError`.
# - Tentar alterar um item de tupla: fazer `myFinalAnswerTuple[0] = "pear"`
#   gera `TypeError` porque tuplas sao imutaveis.
# - Usar chave inexistente no dicionario: acessar `myFavoriteFruitDictionary["Ana"]`
#   quando `"Ana"` nao existe gera `KeyError`.
# - Trocar colchetes, parenteses e chaves sem atencao: `[...]` cria lista,
#   `(...)` cria tupla e `{...}` cria dicionario.
# - Esquecer aspas em strings ou chaves de texto: escrever `apple` sem aspas
#   faz o Python procurar uma variavel chamada `apple` e gerar `NameError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar este arquivo com `python3 collections.py`, a saida esperada na
# tela e:
#
# ['apple', 'banana', 'cherry']
# <class 'list'>
# apple
# banana
# cherry
# ['apple', 'banana', 'orange']
# ('apple', 'banana', 'pineapple')
# <class 'tuple'>
# apple
# banana
# pineapple
# {'Akua': 'apple', 'Saanvi': 'banana', 'Paulo': 'pineapple'}
# <class 'dict'>
# apple
# banana
# pineapple


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: demonstrates three collection types in Python. First
# it creates a fruit list (`myFruitList`), prints it and its type (`list`),
# accesses each element by position (starting at 0), and changes the third
# item from `"cherry"` to `"orange"`. Next it creates a tuple
# (`myFinalAnswerTuple`), which is like a list but immutable (cannot be
# changed after creation), and accesses its items by position. Finally it
# creates a dictionary (`myFavoriteFruitDictionary`) mapping names to favorite
# fruits and looks up each fruit by name.
#
# Everyday analogy:
# - List: a numbered shelf (0, 1, 2) where you can swap or replace items.
# - Tuple: a display case you can read in order, but whose items cannot be
#   swapped once set.
# - Dictionary: a labeled card index with names (like "Akua", "Saanvi",
#   "Paulo") where each name points to a matching value.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python when running the script and is only for human notes.
#
# --- Exercise 1: List (`list`)
# - `myFruitList = ["apple", "banana", "cherry"]`: `myFruitList` is the
#   variable name, `=` assigns the value, and `[...]` (square brackets)
#   creates an ordered list separated by commas with three strings.
# - `print(myFruitList)`: prints the list to the screen.
# - `print(type(myFruitList))`: `type(...)` returns the type (`<class 'list'>`)
#   and `print(...)` prints it.
# - `print(myFruitList[0])`, `print(myFruitList[1])`, `print(myFruitList[2])`:
#   square brackets after the list access an item by index (position).
#   Indexing starts at `0` (`0` = first, `1` = second, `2` = third).
# - `myFruitList[2] = "orange"`: accesses index `2` (`"cherry"`) and
#   replaces it with `"orange"`. Lists are mutable.
# - `print(myFruitList)`: prints the updated list.
#
# --- Exercise 2: Tuple (`tuple`)
# - `myFinalAnswerTuple = ("apple", "banana", "pineapple")`: `(...)`
#   (parentheses) with comma-separated items creates a tuple. Tuples are
#   immutable: you cannot change, add, or remove items after creation.
# - `print(myFinalAnswerTuple)` and `print(type(myFinalAnswerTuple))`: print
#   the tuple and its type (`<class 'tuple'>`).
# - `print(myFinalAnswerTuple[0])`, `print(myFinalAnswerTuple[1])`,
#   `print(myFinalAnswerTuple[2])`: read each element by index (starting at
#   `0`).
#
# --- Exercise 3: Dictionary (`dict`)
# - `myFavoriteFruitDictionary = { ... }`: `{...}` (curly braces) creates a
#   dictionary of `key : value` pairs. Here the keys are `"Akua"`,
#   `"Saanvi"`, and `"Paulo"` (strings), and the values are `"apple"`,
#   `"banana"`, and `"pineapple"`.
# - `print(myFavoriteFruitDictionary)` and `print(type(myFavoriteFruitDictionary))`:
#   print the dictionary and its type (`<class 'dict'>`).
# - `print(myFavoriteFruitDictionary["Akua"])` (and likewise for `"Saanvi"`
#   and `"Paulo"`): uses the key in square brackets to look up its value.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value.
# - `for`: loop construct that iterates over items in a sequence.
# - `if`: conditional statement that runs a block only when a condition is
#   true.
# - indentation: leading spaces at the start of a line to group code blocks
#   (seen visually inside the dictionary literal here, while Python groups
#   the dictionary body until `}`).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: string literals (`"apple"`, `"banana"`, `"cherry"`,
#    `"orange"`, `"pineapple"`, and the key names) enter when building the
#    list, tuple, and dictionary. Numeric indexes (`0`, `1`, `2`) and keys
#    (`"Akua"`, `"Saanvi"`, `"Paulo"`) enter when reading or updating items.
# 2) What changes along the way: `myFruitList[2] = "orange"` updates the
#    third item in the list in place. The tuple stays unchanged, and the
#    dictionary maps each key to its stored fruit.
# 3) What comes out as result: each `print(...)` sends values or types to the
#    terminal, one line at a time, in execution order.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Thinking the first index is `1`: Python indexes start at `0`. The third
#   item is index `2`. Using `myFruitList[3]` on a 3-item list raises an
#   `IndexError`.
# - Trying to modify a tuple item: running `myFinalAnswerTuple[0] = "pear"`
#   raises a `TypeError` because tuples are immutable.
# - Looking up a missing dictionary key: accessing `myFavoriteFruitDictionary["Ana"]`
#   when `"Ana"` is not present raises a `KeyError`.
# - Confusing brackets, parentheses, and braces: `[...]` makes a list,
#   `(...)` makes a tuple, and `{...}` makes a dictionary.
# - Forgetting quotes around strings or text keys: writing `apple` without
#   quotes makes Python look for a variable named `apple` and raise a
#   `NameError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running this script with `python3 collections.py` produces this screen
# output:
#
# ['apple', 'banana', 'cherry']
# <class 'list'>
# apple
# banana
# cherry
# ['apple', 'banana', 'orange']
# ('apple', 'banana', 'pineapple')
# <class 'tuple'>
# apple
# banana
# pineapple
# {'Akua': 'apple', 'Saanvi': 'banana', 'Paulo': 'pineapple'}
# <class 'dict'>
# apple
# banana
# pineapple

myFruitList = ["apple", "banana", "cherry"]
print(myFruitList)
print(type(myFruitList))

print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])

myFruitList[2] = "orange"
print(myFruitList)

myFinalAnswerTuple = ("apple", "banana", "pineapple")
print(myFinalAnswerTuple)
print(type(myFinalAnswerTuple))

print(myFinalAnswerTuple[0])
print(myFinalAnswerTuple[1])
print(myFinalAnswerTuple[2])

myFavoriteFruitDictionary = {
  "Akua" : "apple",
  "Saanvi" : "banana",
  "Paulo" : "pineapple"
}
print(myFavoriteFruitDictionary)
print(type(myFavoriteFruitDictionary))

print(myFavoriteFruitDictionary["Akua"])
print(myFavoriteFruitDictionary["Saanvi"])
print(myFavoriteFruitDictionary["Paulo"])