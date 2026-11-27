# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: cria duas variaveis (`name` como string e `age` como
# inteiro) e imprime duas mensagens no console usando concatenacao com `+` e
# conversao de tipo com `str(...)`. O objetivo do laboratorio e usar esse
# script curto para praticar pontos de interrupcao (breakpoints), expressao
# de observacao (WATCH), avanco linha a linha (Step Over) e continuacao
# (Continue) no depurador do VS Code / Python Debugger.
#
# Analogia do dia a dia: e como pausar a leitura de uma receita passo a
# passo, olhar o conteudo de cada ingrediente na mesa a cada parada e so
# passar para o proximo trecho quando voce mandar continuar.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Variaveis e impressoes:
# - `name = "John"`: cria a variavel `name` e atribui a string `"John"`
#   usando o operador de atribuicao `=`. Na depuracao, antes de essa linha
#   executar, `name` ainda nao existe no escopo; apos `Step Over`, passa a
#   valer `'John'`.
# - `print("Hello " + name + ".")`: concatena (`+`) tres strings (`"Hello "`,
#   `name` e `"."`) e envia a frase resultante para o console usando a funcao
#   pronta `print(...)`.
# - `age = 40`: cria a variavel `age` e atribui o numero inteiro (`int`) `40`.
# - `print(name + " is " + str(age) + " years old.")`: converte o inteiro
#   `age` para string (`str`) via `str(age)` (type casting), concatena com
#   `+` as demais partes do texto e exibe a frase completa no console.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `if` / `else`: estruturas condicionais para testar condicoes e escolher
#   caminhos.
# - `for` / `while`: lacos de repeticao para percorrer colecoes ou repetir
#   enquanto uma condicao for verdadeira.
# - indentacao (recuo de bloco): todas as linhas ficam no nivel inicial (sem
#   recuo), pois nao ha blocos `def`, `if`, `for` ou `while` neste script.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: os valores literais `"John"` (`str`) e `40` (`int`) entram
#    nas variaveis `name` e `age` via atribuicao `=`.
# 2) O que muda no meio do caminho: `name` e concatenada com `"Hello "` e
#    `"."` na primeira impressao; na segunda, `age` (`int`) e convertida em
#    `'40'` (`str`) por `str(age)` e concatenada com os textos ao redor.
#    Durante a depuracao, breakpoints e `WATCH` permitem inspecionar `name` e
#    `age` em momentos especificos da execucao.
# 3) O que sai como resultado: cada `print(...)` envia a linha formatada para
#    a saida padrao (console/terminal).


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer `str(age)` na concatenacao com `+`: tentar `"... " + age + " ..."`
#   sem converter `age` para string gera `TypeError`.
# - Confundir Step Over com Continue: `Step Over` avanca uma linha por vez;
#   `Continue` segue rodando ate o proximo breakpoint ou ate o fim do
#   programa.
# - Olhar o valor de `age` antes de a linha `age = 40` executar: em
#   `VARIABLES` ou `WATCH`, a variavel so aparece/atualiza depois que a
#   linha de atribuicao e executada.
# - Colocar breakpoint em linha vazia ou comentario: o depurador pode nao
#   parar exatamente ali; prefira linhas com codigo executavel (como as
#   linhas 1 e 4).
# - Confundir `=` com `==`: `=` atribui valor a variaveis; `==` compara
#   igualdade.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar `python3 debugger.py` (ou rodar pelo depurador ate o fim), a
# saida no console sera:
#
# Hello John.
# John is 40 years old.


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: creates two variables (`name` as a string and `age` as
# an integer) and prints two sentences to the console using `+` string
# concatenation and `str(...)` type conversion. The lab uses this short
# script to practice breakpoints, `WATCH` expressions, line-by-line stepping
# (`Step Over`), and resuming execution (`Continue`) in the VS Code / Python
# debugger.
#
# Everyday analogy: think of pausing a recipe step by step, checking what
# each ingredient holds at each stop, and only moving forward when you tell
# execution to continue.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Variables and print statements:
# - `name = "John"`: creates `name` and assigns the string `"John"` via the
#   assignment operator `=`. While debugging, before this line runs, `name`
#   is not defined yet; after `Step Over`, it becomes `'John'`.
# - `print("Hello " + name + ".")`: concatenates (`+`) three strings
#   (`"Hello "`, `name`, and `"."`) and sends the resulting text to the
#   console using the built-in `print(...)` function.
# - `age = 40`: creates `age` and assigns the integer (`int`) `40`.
# - `print(name + " is " + str(age) + " years old.")`: casts the integer
#   `age` to a string (`str`) with `str(age)`, concatenates (`+`) it with
#   the surrounding text, and prints the sentence to the console.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.
# - `if` / `else`: conditional statements used to test conditions and choose
#   branches.
# - `for` / `while`: loop constructs for iterating over collections or
#   repeating while a condition is true.
# - block indentation: all statements sit at top level (no leading spaces)
#   because there are no `def`, `if`, `for`, or `while` blocks here.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: literal values `"John"` (`str`) and `40` (`int`) enter
#    `name` and `age` via `=` assignment.
# 2) What changes along the way: `name` is joined with `"Hello "` and `"."`
#    in the first print; in the second print, `age` (`int`) is converted to
#    `'40'` (`str`) by `str(age)` and joined with the text pieces. During
#    debugging, breakpoints and `WATCH` let you inspect `name` and `age` at
#    specific execution points.
# 3) What comes out as result: each `print(...)` writes its formatted line to
#    standard output (console/terminal).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting `str(age)` when concatenating with `+`: writing
#   `"... " + age + " ..."` without casting `age` to a string raises
#   `TypeError`.
# - Confusing Step Over with Continue: `Step Over` advances one line at a
#   time; `Continue` runs until the next breakpoint or program completion.
# - Expecting `age` to show `40` before line 4 executes: in `VARIABLES` or
#   `WATCH`, a variable only gets its new value after its assignment line
#   runs.
# - Placing breakpoints on blank or comment lines: the debugger may not
#   break there as expected; place breakpoints on executable code lines
#   (such as lines 1 and 4).
# - Confusing `=` with `==`: `=` assigns values to variables; `==` tests
#   equality.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running `python3 debugger.py` (or running the debugger through completion)
# prints to the console:
#
# Hello John.
# John is 40 years old.

name = "John"
print("Hello " + name + ".")
age = 40
print(name + " is " + str(age) + " years old.")