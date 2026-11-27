# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# Esse codigo mostra uma frase inicial sobre tipos numericos e depois testa
# diferentes valores dentro da mesma variavel `myValue`: um inteiro (`1`), um
# decimal (`3.14`), um numero complexo (`5j`) e valores booleanos (`True` e
# `False`). A cada troca, ele exibe o valor, o tipo de dado e uma frase
# montada com texto e tipo.
#
# Analogia: e como trocar o conteudo de uma mesma caixa com etiqueta `myValue`
# e, a cada item colocado la dentro, anotar o que esta na caixa e de qual
# categoria esse item faz parte.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. O Python ignora tudo que vem depois de `#` na
# mesma linha.
#
# `print("Python has three numeric types: int, float, and complex")`:
# - `print(...)`: funcao pronta do Python que escreve na saida padrao (tela).
# - `(...)`: parenteses que recebem os argumentos da funcao.
# - `"..."`: aspas duplas que delimitam um texto (`str` / string).
#
# Bloco `int`:
# - `myValue = 1`: cria ou atualiza a variavel `myValue` usando o operador de
#   atribuicao `=` com o numero inteiro `1` (`int`).
# - `print(myValue)`: exibe o valor guardado em `myValue` (`1`).
# - `print(type(myValue))`: `type(...)` descobre o tipo do valor (`int`) e
#   `print(...)` mostra `<class 'int'>`.
# - `print(str(myValue) + " is of the data type " + str(type(myValue)))`:
#   `str(...)` converte valores em texto (`string`), e `+` junta (concatena)
#   os textos em uma frase so.
#
# Bloco `float`:
# - `myValue = 3.14`: substitui o valor anterior de `myValue` por um numero
#   decimal (`float`). Em Python, decimais usam ponto `.`.
# - Os tres `print(...)` seguintes repetem o mesmo processo para `3.14`.
#
# Bloco `complex`:
# - `myValue = 5j`: atribui um numero complexo (`complex`) com parte
#   imaginaria `5j`. Em Python, a unidade imaginaria e representada por `j`
#   (ou `J`).
# - Os tres `print(...)` seguintes mostram o valor e o tipo `<class 'complex'>`.
#
# Bloco `bool`:
# - `myValue = True` e depois `myValue = False`: atribui valores booleanos
#   (`bool`), que representam verdadeiro (`True`) e falso (`False`). Em Python,
#   `bool` e um subtipo de `int` (`True` vale `1` e `False` vale `0` em
#   contas).
# - Os `print(...)` mostram o valor booleano e `<class 'bool'>`.
#
# Termos da sua estrutura que nao aparecem aqui:
# - `def`: palavra-chave para definir uma funcao nova.
# - `return`: devolve um valor de dentro de uma funcao.
# - `for`: laco de repeticao sobre uma sequencia.
# - `if`: condicao para executar um bloco se algo for verdadeiro.
# - `[...]`: colchetes, comuns em listas ou indices.
# - indentacao: recuo com espacos no inicio da linha para definir blocos.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) Entrada: cada atribuicao (`myValue = ...`) coloca um novo valor na
#    memoria associado ao nome `myValue`.
# 2) Transformacao: a cada bloco, o valor antigo de `myValue` e substituido
#    pelo novo. `type(...)` le o tipo atual e `str(...)` transforma numeros,
#    booleanos e tipos em texto para que `+` consiga juntar tudo.
# 3) Saida: cada `print(...)` envia linhas de texto para o terminal, na
#    ordem em que aparecem no arquivo.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Usar `verdadeiro` ou `falso` no codigo: as palavras-chave em Python sao
#   `True` e `False`, com inicial maiuscula. Escrever em portugues causa
#   `NameError`.
# - Chamar `bool` de "tipo falso": o enunciado traduzido traduziu "fake" como
#   "falso", mas `bool` e um tipo real em Python.
# - Usar virgula em decimal (`3,14`): em Python, numero decimal usa ponto
#   (`3.14`). Virgula cria tupla ou causa erro.
# - Esquecer `str(...)` com `+`: somar `str + int` ou `str + type` direto com
#   `+` gera `TypeError`.
# - Reutilizar `myValue`: como o mesmo nome e usado varias vezes, cada nova
#   atribuicao apaga a anterior.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao rodar o arquivo inteiro com `python3 arquivo.py`, a saida esperada e:
#
# Python has three numeric types: int, float, and complex
# 1
# <class 'int'>
# 1 is of the data type <class 'int'>
# 3.14
# <class 'float'>
# 3.14 is of the data type <class 'float'>
# 5j
# <class 'complex'>
# 5j is of the data type <class 'complex'>
# True
# <class 'bool'>
# True is of the data type <class 'bool'>
# False
# <class 'bool'>
# False is of the data type <class 'bool'>


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# This code prints an introductory line about numeric types and then assigns
# different values to the same variable `myValue`: an integer (`1`), a decimal
# (`3.14`), a complex number (`5j`), and boolean values (`True` and `False`).
# For each value, it prints the value itself, its data type, and a sentence
# combining text and type information.
#
# Analogy: imagine putting different items one by one into a box labeled
# `myValue`, checking what is inside each time, and reading out both the item
# and its category.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Python ignores everything after `#` on that line.
#
# `print("Python has three numeric types: int, float, and complex")`:
# - `print(...)`: built-in Python function that writes output to the screen.
# - `(...)`: parentheses holding the arguments passed to the function.
# - `"..."`: double quotes marking a text literal (`str` / string).
#
# `int` block:
# - `myValue = 1`: assigns the integer (`int`) value `1` to the variable
#   `myValue` using the assignment operator `=`.
# - `print(myValue)`: prints the current value stored in `myValue` (`1`).
# - `print(type(myValue))`: `type(...)` returns the value's type (`int`),
#   and `print(...)` outputs `<class 'int'>`.
# - `print(str(myValue) + " is of the data type " + str(type(myValue)))`:
#   `str(...)` converts values into text (`string`), and `+` joins
#   (concatenates) those strings into one line.
#
# `float` block:
# - `myValue = 3.14`: replaces `myValue`'s previous value with a floating-point
#   number (`float`). Python uses a dot `.` for decimal points.
# - The next three `print(...)` calls repeat the output steps for `3.14`.
#
# `complex` block:
# - `myValue = 5j`: assigns a complex number (`complex`) with imaginary part
#   `5j`. Python uses `j` (or `J`) for the imaginary unit.
# - The next three `print(...)` calls show the value and `<class 'complex'>`.
#
# `bool` block:
# - `myValue = True` and then `myValue = False`: assigns boolean values
#   (`bool`). In Python, `bool` is a subclass of `int`, where `True` behaves
#   like `1` and `False` behaves like `0` in numeric operations.
# - The `print(...)` calls display the boolean value and `<class 'bool'>`.
#
# Terms from your structure not used in this snippet:
# - `def`: keyword used to define a new function.
# - `return`: sends a value back from inside a function.
# - `for`: loop construct used to iterate over items in a sequence.
# - `if`: conditional statement that runs a block only when a condition is
#   true.
# - square brackets `[...]`: commonly used to create lists or access items
#   by index or key.
# - indentation: leading spaces at the start of a line that group code blocks.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) Input: each assignment (`myValue = ...`) binds a value in memory to the
#    name `myValue`.
# 2) Transformation: each block overwrites the prior value in `myValue`.
#    `type(...)` inspects the current type, and `str(...)` turns values and
#    types into strings so `+` can join them cleanly.
# 3) Output: each `print(...)` call sends formatted text lines to standard
#    output in top-to-bottom order.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Using translated boolean words like `verdadeiro` or `falso`: Python
#   keywords are `True` and `False` (capitalized). Using other words raises
#   `NameError`.
# - Calling `bool` a "fake data type": a machine translation of "fake" as
#   "falso" can confuse `bool` with the word false, but `bool` is a real type.
# - Using a comma instead of a dot in decimals (`3,14`): decimals in Python
#   require a dot (`.`).
# - Forgetting `str(...)` before `+`: joining a string with a non-string via
#   `+` raises `TypeError`.
# - Reusing `myValue`: assigning a new value overwrites the previous one in
#   that variable.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running the full file with `python3 script.py` produces:
#
# Python has three numeric types: int, float, and complex
# 1
# <class 'int'>
# 1 is of the data type <class 'int'>
# 3.14
# <class 'float'>
# 3.14 is of the data type <class 'float'>
# 5j
# <class 'complex'>
# 5j is of the data type <class 'complex'>
# True
# <class 'bool'>
# True is of the data type <class 'bool'>
# False
# <class 'bool'>
# False is of the data type <class 'bool'>

print("Python has three numeric types: int, float, and complex")

myValue = 1
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))

myValue = 3.14
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))

myValue = 5j
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))

myValue = True
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))

myValue = False
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))