# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: mostra como trabalhar com textos (`str` / string) em
# Python. Ele cria e exibe uma frase, verifica o tipo dela (`<class 'str'>`),
# junta duas palavras para formar uma nova (`waterfall`), pede tres informacoes
# digitadas pelo usuario no terminal (`name`, `color` e `animal`) e monta uma
# frase final formatada com essas respostas.
#
# Analogia do dia a dia: e como preencher uma ficha simples no balcao. Primeiro
# voce anota um recado e confere a etiqueta do tipo, depois cola duas metades
# de palavra para formar uma so, faz tres perguntas para quem esta na sua
# frente e, no fim, le uma frase completa juntando as respostas.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de rodar e serve apenas para leitura humana.
#
# --- Bloco 1 (Exercicio 1 - tipo `str`):
# - `myString = "This is a string."`: `myString` e o nome de uma variavel
#   (um espaco na memoria com um nome), `=` e o operador de atribuicao (guarda
#   o valor da direita no nome da esquerda), e `"This is a string."` e um
#   texto literal (string) delimitado por aspas duplas `"`.
# - `print(myString)`: chama a funcao pronta `print(...)` passando `myString`
#   como argumento (entrada entre parenteses) para exibir o texto na tela.
# - `print(type(myString))`: `type(...)` e uma funcao pronta que descobre o
#   tipo do valor (`str`), e `print(...)` mostra `<class 'str'>`.
# - `print(myString + " is of the dados type " + str(type(myString)))`:
#   `str(...)` converte o retorno de `type(myString)` para texto (`str`), e
#   `+` faz concatenacao (junta textos em sequencia).
#
# --- Bloco 2 (Exercicio 2 - concatenacao):
# - `firstString = "water"` e `secondString = "fall"`: criam duas variaveis
#   guardando strings.
# - `thirdString = firstString + secondString`: com strings, o simbolo `+`
#   junta os dois textos sem adicionar espaco automatico, resultando em
#   `"waterfall"`.
# - `print(thirdString)`: exibe `waterfall` na tela.
#
# --- Bloco 3 (Exercicio 3 - entrada do usuario com `input()`):
# - `name = input("What is your name? ")`: `input(...)` e uma funcao pronta
#   que mostra a pergunta entre parenteses, pausa o programa e espera o
#   usuario digitar algo e apertar ENTER. O texto digitado sempre volta como
#   `str` e e guardado em `name`.
# - `print(name)`: exibe na tela o valor guardado em `name`.
#
# --- Bloco 4 (Exercicio 4 - formatacao de saida com `.format()`):
# - `color = input("What is your favorite color?  ")` e
#   `animal = input("What is your favorite animal?  ")`: pedem mais duas
#   respostas ao usuario e guardam cada uma como `str` em `color` e `animal`.
# - `print("{}, you like a {} {}!".format(name,color,animal))`: a string tem
#   tres pares de chaves `{}` funcionando como espacos reservados
#   (placeholders). O metodo `.format(name,color,animal)` substitui o
#   primeiro `{}` por `name`, o segundo por `color` e o terceiro por `animal`,
#   na ordem em que aparecem. Depois `print(...)` mostra a frase pronta.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave para criar (definir) uma funcao nova.
# - `return`: palavra-chave para devolver um valor de dentro de uma funcao.
# - `for`: laco de repeticao para percorrer itens em sequencia.
# - `if`: condicao para executar um bloco apenas se algo for verdadeiro.
# - `[...]`: colchetes, comuns para criar listas ou acessar indices.
# - indentacao: recuo com espacos no inicio da linha para definir blocos de
#   codigo (aqui todas as linhas ficam no nivel principal, sem recuo).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: textos fixos escritos no codigo (`"This is a string."`,
#    `"water"`, `"fall"`, `" is of the dados type "`, `"{}, you like a {} {}!"`)
#    e tres entradas digitadas pelo teclado em tempo de execucao via `input()`.
# 2) O que muda no meio do caminho: `firstString` e `secondString` sao
#    coladas formando `"waterfall"` em `thirdString`. As tres respostas
#    digitadas entram como `str` em `name`, `color` e `animal`. Na quarta linha,
#    `type(myString)` e convertido em `str` com `str(...)` para poder ser
#    concatenado com `+`. Na ultima linha, `.format(...)` preenche cada `{}`
#    com `name`, `color` e `animal`.
# 3) O que sai como resultado: cada `print(...)` envia linhas de texto para o
#    terminal, na ordem em que o script e executado de cima para baixo.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer que `input()` sempre devolve `str`: mesmo que voce digite
#   numeros, `input()` retorna texto. Para fazer contas depois, precisa
#   converter com `int(...)` ou `float(...)`.
# - Esperar espaco automatico ao juntar strings com `+`: `"water" + "fall"`
#   vira `"waterfall"`, colado. Se quiser espaco, precisa colocar `" "`.
# - Quantidade diferente de `{}` e variaveis no `.format()`: se houver mais
#   `{}` do que argumentos dentro de `.format(...)`, o Python gera `IndexError`.
# - Misturar aspas ou esquecer aspas em textos: abrir com `"` e fechar com `'`
#   gera `SyntaxError`; escrever texto sem aspas gera `NameError`.
# - Errar maiusculas e minusculas: `print`, `type`, `str`, `input` e `format`
#   sao todos em letras minusculas.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Suponha que voce rode o arquivo no terminal e digite `Maria`, `blue` e
# `dog` quando o programa perguntar. A saida esperada na tela sera:
#
# This is a string.
# <class 'str'>
# This is a string. is of the dados type <class 'str'>
# waterfall
# What is your name? Maria
# Maria
# What is your favorite color?  blue
# What is your favorite animal?  dog
# Maria, you like a blue dog!


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: shows how to work with text (`str` / string) in
# Python. It creates and displays a sentence, checks its type (`<class 'str'>`),
# joins two words into a new one (`waterfall`), asks for three typed inputs
# from the user in the terminal (`name`, `color`, and `animal`), and builds a
# formatted final sentence with those answers.
#
# Everyday analogy: it is like filling out a simple form at a counter. First
# you write a note and check its label type, then you glue two word halves
# together into one word, ask three questions to the person in front of you,
# and finally read a full sentence combining the answers.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human reading.
#
# --- Block 1 (Exercise 1 - `str` type):
# - `myString = "This is a string."`: `myString` is a variable name (a named
#   location in memory), `=` is the assignment operator (stores the right-hand
#   value into the left-hand name), and `"This is a string."` is a text
#   literal (string) enclosed in double quotes `"`.
# - `print(myString)`: calls the built-in `print(...)` function passing
#   `myString` as an argument (input inside parentheses) to show it on screen.
# - `print(type(myString))`: `type(...)` is a built-in function that checks
#   the value's type (`str`), and `print(...)` outputs `<class 'str'>`.
# - `print(myString + " is of the dados type " + str(type(myString)))`:
#   `str(...)` converts the return value of `type(myString)` into text (`str`),
#   and `+` concatenates (joins) strings in sequence.
#
# --- Block 2 (Exercise 2 - concatenation):
# - `firstString = "water"` and `secondString = "fall"`: create two variables
#   storing strings.
# - `thirdString = firstString + secondString`: with strings, `+` joins the
#   two texts without adding an automatic space, resulting in `"waterfall"`.
# - `print(thirdString)`: prints `waterfall` to the screen.
#
# --- Block 3 (Exercise 3 - user input with `input()`):
# - `name = input("What is your name? ")`: `input(...)` is a built-in function
#   that prints the prompt inside parentheses, pauses execution, and waits for
#   the user to type something and press ENTER. The typed input always comes
#   back as `str` and is saved in `name`.
# - `print(name)`: prints the value stored in `name` to the screen.
#
# --- Block 4 (Exercise 4 - output formatting with `.format()`):
# - `color = input("What is your favorite color?  ")` and
#   `animal = input("What is your favorite animal?  ")`: ask two more
#   questions and store each answer as a `str` in `color` and `animal`.
# - `print("{}, you like a {} {}!".format(name,color,animal))`: the string has
#   three pairs of curly braces `{}` acting as placeholders. The method
#   `.format(name,color,animal)` replaces the first `{}` with `name`, the
#   second with `color`, and the third with `animal`, in order. Then
#   `print(...)` outputs the completed sentence.
#
# --- Terms from your template not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value.
# - `for`: loop construct used to iterate over items in sequence.
# - `if`: conditional statement to run a block only when something is true.
# - `[...]`: square brackets, commonly used to create lists or access indexes.
# - indentation: leading spaces at the start of a line to define code blocks
#   (here all lines sit at the top level with no indentation).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: fixed text literals written in the code (`"This is a string."`,
#    `"water"`, `"fall"`, `" is of the dados type "`, `"{}, you like a {} {}!"`)
#    and three keyboard inputs entered at runtime through `input()`.
# 2) What changes along the way: `firstString` and `secondString` are joined
#    into `"waterfall"` inside `thirdString`. The three typed answers enter as
#    `str` in `name`, `color`, and `animal`. On the fourth line, `type(myString)`
#    is converted to `str` using `str(...)` so it can be concatenated with `+`.
#    On the last line, `.format(...)` fills each `{}` with `name`, `color`,
#    and `animal`.
# 3) What comes out as result: each `print(...)` sends text lines to standard
#    output (terminal) in top-to-bottom execution order.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting that `input()` always returns `str`: even if you type numbers,
#   `input()` returns text. To do math later, convert with `int(...)` or
#   `float(...)`.
# - Expecting an automatic space when joining strings with `+`: `"water" + "fall"`
#   becomes `"waterfall"`, joined directly. Include `" "` if you want a space.
# - Mismatched number of `{}` and variables in `.format()`: if there are more
#   `{}` placeholders than arguments inside `.format(...)`, Python raises
#   `IndexError`.
# - Mixing quotes or forgetting quotes around text: opening with `"` and
#   closing with `'` causes `SyntaxError`; writing unquoted text causes
#   `NameError`.
# - Wrong capitalization: `print`, `type`, `str`, `input`, and `format` are all
#   lowercase.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Suppose you run the file in the terminal and type `Maria`, `blue`, and
# `dog` when prompted. The expected output on screen will be:
#
# This is a string.
# <class 'str'>
# This is a string. is of the dados type <class 'str'>
# waterfall
# What is your name? Maria
# Maria
# What is your favorite color?  blue
# What is your favorite animal?  dog
# Maria, you like a blue dog!

myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the dados type " + str(type(myString)))

firstString = "water"
secondString = "fall"
thirdString = firstString + secondString
print(thirdString)

name = input("What is your name? ")
print(name)

color = input("What is your favorite color?  ")
animal = input("What is your favorite animal?  ")
print("{}, you like a {} {}!".format(name,color,animal))