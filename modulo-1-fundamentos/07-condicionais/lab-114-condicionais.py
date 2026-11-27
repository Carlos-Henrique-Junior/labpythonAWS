# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: cria um atendimento simples em duas etapas usando
# condicionais (`if`, `elif` e `else`). Primeiro pergunta se o usuario precisa
# enviar um pacote (`yes` ou `no`) e responde de acordo. Depois pergunta se o
# usuario quer selos (`stamps`), envelope (`envelope`) ou copia (`copy`); se
# escolher copia, pergunta a quantidade e exibe uma frase formatada com o
# numero informado.
#
# Analogia do dia a dia: e como falar com o atendente de um correio. Primeiro
# voce diz se quer mandar um pacote ou nao, e o atendente da a resposta certa.
# Depois ele pergunta qual servico extra voce quer e, se pedir copias, pergunta
# quantas sao antes de entregar.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de rodar e serve apenas para leitura humana.
#
# --- Primeiro bloco (Exercicios 1 e 2 - `if` e `else`):
# - `userReply = input("Do you need to ship a package? (Enter yes or no) ")`:
#   `input(...)` exibe a pergunta na tela, pausa o programa e espera o usuario
#   digitar algo e apertar ENTER. O valor volta como texto (`str`) e fica
#   guardado na variavel `userReply` via operador de atribuicao `=`.
# - `if userReply == "yes":`: `if` e uma palavra-chave condicional que roda o
#   bloco abaixo apenas se a condicao for verdadeira. `==` e o operador de
#   comparacao de igualdade (verifica se o conteudo de `userReply` e igual a
#   `"yes"`). Os dois-pontos `:` abrem o bloco recuado.
# - `    print("We can help you ship that package!")`: linha recuada com
#   indentacao (4 espacos) que pertence ao `if` e exibe a mensagem na tela.
# - `else:`: palavra-chave que define o caminho alternativo caso a condicao do
#   `if` seja falsa.
# - `    print("Please come back when you need to ship a package. Thank you.")`:
#   linha recuada que roda quando `userReply` nao e `"yes"`.
#
# --- Segundo bloco (Exercicio 3 - `if`, `elif` e `else`):
# - `userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")`:
#   reutiliza a variavel `userReply` com a nova resposta digitada pelo usuario.
# - `if userReply == "stamps":`: primeira verificacao da nova pergunta.
# - `    print("We have many stamp designs to choose from.")`: roda se o
#   usuario digitou `"stamps"`.
# - `elif userReply == "envelope":`: `elif` (contracao de "else if") so e
#   testado se o `if` anterior foi falso. Verifica se `userReply` e igual a
#   `"envelope"`.
# - `    print("We have many envelope sizes to choose from.")`: roda se
#   `userReply` for `"envelope"`.
# - `elif userReply == "copy":`: testado apenas se os anteriores foram
#   falsos. Verifica se `userReply` e igual a `"copy"`.
# - `    copies = input("How many copies would you like? (Enter a number) ")`:
#   linha dentro do `elif` (recuada com 4 espacos) que pergunta a quantidade e
#   guarda o texto digitado em `copies`.
# - `    print("Here are {} copies.".format(copies))`: usa `{}` como espaco
#   reservado e `.format(copies)` para inserir o valor de `copies` no texto.
# - `else:`: roda se nenhuma das condicoes anteriores (`"stamps"`,
#   `"envelope"`, `"copy"`) for verdadeira.
# - `    print("Thank you, please come again.")`: mensagem padrao de
#   encerramento desse bloco.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `for`: laco de repeticao para percorrer itens em uma sequencia.
# - `[...]`: colchetes, comuns para criar listas ou acessar indices.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: as respostas digitadas pelo teclado entram via `input(...)`
#    como `str` em `userReply` (duas vezes) e em `copies` (quando escolhe
#    `"copy"`).
# 2) O que muda no meio do caminho: `==` compara o texto de `userReply` com
#    as opcoes previstas (`"yes"`, `"stamps"`, `"envelope"`, `"copy"`). Apenas
#    o primeiro bloco cuja condicao seja verdadeira e executado; os demais
#    ramos (`elif`/`else`) sao pulados. Se escolher `"copy"`, `copies` entra
#    dentro de `"{}".format(copies)`.
# 3) O que sai como resultado: cada `print(...)` envia a mensagem do caminho
#    escolhido para a saida padrao (terminal).


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Confundir `=` com `==`: `=` atribui um valor a uma variavel; `==`
#   compara se dois valores sao iguais. Escrever `if userReply = "yes":` gera
#   `SyntaxError`.
# - Errar a indentacao: o Python exige o mesmo recuo (geralmente 4 espacos)
#   para as linhas dentro de cada `if`, `elif` ou `else`. Recuo errado gera
#   `IndentationError`.
# - Sensibilidade a maiusculas, minusculas e espacos extras: `"Yes"` ou
#   `"yes "` nao sao iguais a `"yes"` em `==`.
# - Achar que mais de um `elif` roda na mesma decisao: em uma cadeia
#   `if / elif / elif / else`, assim que uma condicao e verdadeira, o Python
#   sai da estrutura e nao testa as seguintes.
# - Esquecer os dois-pontos `:` ao final de `if`, `elif` e `else`: gera
#   `SyntaxError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Suponha que voce rode o script e digite `yes`, depois `copy` e depois `2`:
#
# Do you need to ship a package? (Enter yes or no) yes
# We can help you ship that package!
# Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) copy
# How many copies would you like? (Enter a number) 2
# Here are 2 copies.


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: runs a two-step interaction using conditionals (`if`,
# `elif`, and `else`). First it asks whether the user needs to ship a package
# (`yes` or `no`) and prints a response. Next it asks if the user wants
# stamps (`stamps`), an envelope (`envelope`), or a copy (`copy`); if they
# choose copy, it asks how many and prints a formatted message with that
# count.
#
# Everyday analogy: it is like talking to a clerk at a post office counter.
# First you say whether you want to ship a package and get an answer. Then
# the clerk asks what extra service you want and, if you ask for copies, asks
# how many before giving the final reply.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- First block (Exercises 1 and 2 - `if` and `else`):
# - `userReply = input("Do you need to ship a package? (Enter yes or no) ")`:
#   `input(...)` shows the prompt on screen, pauses execution, and waits for
#   the user to type text and press ENTER. The input comes back as a string
#   (`str`) and is stored in `userReply` via the assignment operator `=`.
# - `if userReply == "yes":`: `if` is a conditional keyword that runs the
#   indented block below only when its condition is true. `==` is the equality
#   comparison operator (checks if `userReply` equals `"yes"`). The colon `:`
#   starts the indented block.
# - `    print("We can help you ship that package!")`: indented line (4 spaces)
#   inside the `if` block that prints the message.
# - `else:`: keyword that defines the fallback branch when the `if` condition
#   is false.
# - `    print("Please come back when you need to ship a package. Thank you.")`:
#   indented line that runs when `userReply` is not `"yes"`.
#
# --- Second block (Exercise 3 - `if`, `elif`, and `else`):
# - `userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")`:
#   overwrites `userReply` with the new answer typed by the user.
# - `if userReply == "stamps":`: first check for the new question.
# - `    print("We have many stamp designs to choose from.")`: runs if the
#   user typed `"stamps"`.
# - `elif userReply == "envelope":`: `elif` ("else if") is checked only if
#   the preceding `if` was false. Tests whether `userReply` equals
#   `"envelope"`.
# - `    print("We have many envelope sizes to choose from.")`: runs if
#   `userReply` is `"envelope"`.
# - `elif userReply == "copy":`: checked only if earlier conditions were
#   false. Tests whether `userReply` equals `"copy"`.
# - `    copies = input("How many copies would you like? (Enter a number) ")`:
#   indented line (4 spaces) inside the `elif` block that asks for the count
#   and saves the typed string in `copies`.
# - `    print("Here are {} copies.".format(copies))`: uses `{}` as a
#   placeholder and `.format(copies)` to insert `copies` into the text.
# - `else:`: runs when none of the earlier conditions (`"stamps"`,
#   `"envelope"`, `"copy"`) are true.
# - `    print("Thank you, please come again.")`: default closing message for
#   this block.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send a value back to the
#   caller.
# - `for`: loop construct that iterates over items in a sequence.
# - `[...]`: square brackets, commonly used to create lists or access indexes.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: typed keyboard responses enter through `input(...)` as
#    `str` values into `userReply` (twice) and into `copies` (when `"copy"`
#    is chosen).
# 2) What changes along the way: `==` compares `userReply` against the
#    expected strings (`"yes"`, `"stamps"`, `"envelope"`, `"copy"`). Only the
#    first matching branch executes; remaining `elif`/`else` branches are
#    skipped. For `"copy"`, `copies` is placed into `"{}".format(copies)`.
# 3) What comes out as result: each `print(...)` sends the selected branch's
#    message to standard output (terminal).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Confusing `=` with `==`: `=` assigns a value to a variable; `==` checks
#   whether two values are equal. Writing `if userReply = "yes":` raises a
#   `SyntaxError`.
# - Indentation errors: Python requires consistent indentation (typically 4
#   spaces) for lines inside `if`, `elif`, or `else`. Wrong spacing raises
#   `IndentationError`.
# - Case sensitivity and extra spaces: `"Yes"` or `"yes "` does not equal
#   `"yes"` under `==`.
# - Expecting multiple `elif` branches to run: in an `if / elif / elif / else`
#   chain, once a condition is true, Python skips the rest of the chain.
# - Forgetting the colon `:` after `if`, `elif`, or `else`: raises a
#   `SyntaxError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Suppose you run the script and type `yes`, then `copy`, then `2`:
#
# Do you need to ship a package? (Enter yes or no) yes
# We can help you ship that package!
# Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) copy
# How many copies would you like? (Enter a number) 2
# Here are 2 copies.

userReply = input("Do you need to ship a package? (Enter yes or no) ")

if userReply == "yes":
    print("We can help you ship that package!")
else:
    print("Please come back when you need to ship a package. Thank you.")

userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")