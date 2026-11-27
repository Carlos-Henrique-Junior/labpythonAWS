# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: pega o texto "Hello, World" e manda o computador
# mostrar esse texto na tela.
#
# Analogia do dia a dia: e como escrever um recado em um quadro branco na sala
# de aula. O texto em si e o recado, e o ato de escrever no quadro para todo
# mundo ver e o que o codigo faz.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# O codigo real fica la no final do arquivo. O simbolo "#" inicia um
# COMENTARIO: tudo que vem depois de "#" na mesma linha e ignorado pelo Python
# ao rodar o programa e serve apenas para anotacoes humanas.
#
# Em `print("Hello, World")`, cada parte tem um papel:
# - `print`: e o nome de uma FUNCAO pronta do Python. Uma funcao e um bloco
#   reutilizavel ou comando que executa uma tarefa especifica. `print` exibe
#   informacoes na tela (na saida padrao do programa).
# - `(` e `)` (parenteses): abrem e fecham a entrada de argumentos da funcao.
#   O que vai dentro dos parenteses logo apos o nome da funcao e chamado de
#   ARGUMENTO (o dado enviado para a funcao trabalhar). Sem parenteses, o
#   Python nao executa a funcao; ele apenas aponta para a funcao em si.
# - `"` e `"` (aspas duplas): marcam o inicio e o fim de um TEXTO (na
#   programacao, chamado de STRING, ou sequencia de caracteres). As aspas nao
#   fazem parte do texto exibido; elas avisam ao Python que ali dentro ha texto
#   literal, e nao um comando ou nome de variavel.
# - `Hello, World`: e o conteudo exato do texto a ser mostrado, incluindo
#   letras maiusculas (`H` e `W`), letras minusculas, virgula, espaco apos a
#   virgula e as demais letras.
# - Indentacao (espacos no inicio da linha): aqui nao ha indentacao porque e
#   uma linha solta no nivel principal do arquivo. Em Python, espacos no inicio
#   da linha agrupam blocos de codigo, entao nao coloque espacos a toa no
#   comeco das linhas.
# - Outros termos da sua estrutura que nao aparecem neste trecho:
#   * `def`: palavra-chave usada para criar (definir) uma funcao nova.
#   * `return`: palavra-chave usada dentro de uma funcao para devolver um valor
#     a quem chamou a funcao.
#   * `for`: laco de repeticao para percorrer itens em uma sequencia.
#   * `if`: estrutura condicional para rodar um bloco apenas se uma condicao
#     for verdadeira.
#   * colchetes `[...]`: costumam criar listas ou acessar itens por indice ou
#     chave.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o texto (string) `Hello, World` entra como argumento dentro
#    dos parenteses de `print(...)`.
# 2) O que muda no meio do caminho: o texto em si nao muda. O `print` recebe
#    a string, prepara para a saida (adicionando uma quebra de linha no final
#    por padrao) e envia para a tela ou terminal.
# 3) O que sai como resultado: `Hello, World` aparece na tela sem as aspas.
#    O `print` serve para exibir na tela; ele nao devolve um valor util para
#    guardar em uma variavel e usar depois.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer as aspas: escrever `print(Hello, World)` faz o Python tratar
#   `Hello` e `World` como nomes ou variaveis inexistentes, gerando erro
#   (`SyntaxError` pela virgula fora de texto ou `NameError`).
# - Misturar aspas: abrir com `"` e fechar com `'` (como `"Hello, World'`)
#   gera `SyntaxError`. Use o mesmo tipo de aspas para abrir e fechar.
# - Errar maiusculas ou minusculas: o Python diferencia maiusculas de
#   minusculas. `Print("Hello, World")` ou `PRINT("Hello, World")` gera
#   `NameError`.
# - Esquecer os parenteses: no Python 3, `print` exige parenteses. Escrever
#   `print "Hello, World"` (estilo Python 2) gera `SyntaxError`.
# - Pontuacao diferente: aqui nao ha ponto de exclamacao (`!`). Testes ou
#   exercicios que esperam `"Hello, World!"` tratam isso como diferente de
#   `"Hello, World"`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Imagine que este arquivo se chama `ola.py` e voce o roda com Python:
# - Passo 1: o Python le `print(`.
# - Passo 2: o Python le `"Hello, World"` como texto (string).
# - Passo 3: o Python le `)` e conclui os argumentos.
# - Passo 4: o Python envia o texto para a saida.
#
# Resultado esperado na tela:
# Hello, World


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: takes the text "Hello, World" and tells the computer
# to display that text on the screen.
#
# Everyday analogy: it is like writing a note on a classroom whiteboard. The
# text itself is the note, and writing it on the board so everyone can see it
# is what the code does.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# The actual code line is at the bottom of the file. The "#" symbol starts a
# COMMENT: everything after "#" on the same line is ignored by Python when
# running the program and exists only for human notes.
#
# In `print("Hello, World")`, each part has a clear role:
# - `print`: name of a built-in Python FUNCTION. A function is a reusable
#   block or command that performs a specific task. `print` displays output on
#   the screen (standard output).
# - `(` and `)` (parentheses): open and close the function's argument list.
#   Values placed inside parentheses right after a function name are called
#   ARGUMENTS (the input given to the function). Without parentheses, Python
#   does not run the function; it just refers to the function object itself.
# - `"` and `"` (double quotes): mark the start and end of a TEXT value (in
#   programming, called a STRING, or sequence of characters). The quotes are
#   not part of the printed text; they tell Python that the contents are
#   literal text rather than a command or variable name.
# - `Hello, World`: the exact text content to display, including capital
#   letters (`H` and `W`), lowercase letters, a comma, a space after the
#   comma, and the remaining letters.
# - Indentation (leading spaces at the start of a line): there is no
#   indentation here because this is a single top-level line. In Python,
#   leading spaces group code into blocks, so stray spaces at the start of a
#   line should not be added.
# - Other terms from your structure not used in this snippet:
#   * `def`: keyword used to define a new function.
#   * `return`: keyword used inside a function to send a value back to the
#     caller.
#   * `for`: loop construct used to iterate over items in a sequence.
#   * `if`: conditional statement that runs a block only when a condition is
#     true.
#   * square brackets `[...]`: commonly used to create lists or access items
#     by index or key.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) Input: the text (string) `Hello, World` enters inside the parentheses of
#    `print(...)` as an argument.
# 2) In between: the text itself is not changed. `print` takes the string,
#    formats it for output (adding a newline at the end by default), and sends
#    it to the screen or terminal.
# 3) Output: `Hello, World` appears on the screen without the quotes. The
#    `print` call is for displaying output; it does not return a useful value
#    to store in a variable for later reuse.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting quotes: writing `print(Hello, World)` makes Python treat `Hello`
#   and `World` as undefined names or variables, raising an error (`SyntaxError`
#   from the comma outside quotes or `NameError`).
# - Mismatched quotes: opening with `"` and closing with `'` (such as
#   `"Hello, World'`) raises a `SyntaxError`. Always match opening and closing
#   quotes.
# - Wrong casing: Python is case-sensitive. `Print("Hello, World")` or
#   `PRINT("Hello, World")` raises a `NameError`.
# - Forgetting parentheses: in Python 3, `print` requires parentheses. Writing
#   `print "Hello, World"` (Python 2 syntax) raises a `SyntaxError`.
# - Different punctuation: there is no exclamation mark (`!`) here. Tests or
#   exercises expecting `"Hello, World!"` will treat it as different from
#   `"Hello, World"`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Suppose you save this in a file named `hello.py` and run it with Python:
# - Step 1: Python reads `print(`.
# - Step 2: Python reads `"Hello, World"` as a string literal.
# - Step 3: Python reads `)` and finishes collecting arguments.
# - Step 4: Python sends the text to the output screen.
#
# Expected output on screen:
# Hello, World

print("Hello, World")