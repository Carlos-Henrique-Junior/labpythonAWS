# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: demonstra como executar comandos do sistema/Bash a
# partir do Python usando os modulos `os` (`os.system`) e `subprocess`
# (`subprocess.run`). Ele lista arquivos do diretorio, faz listagem longa
# (`ls -l`), consulta um arquivo especifico (`ls -l README.md`), coleta
# informacoes do sistema (`uname -a`) e lista processos ativos do usuario
# (`ps -x`).
#
# Analogia do dia a dia: e como ter um assistente no teclado do computador.
# Com `os.system`, voce entrega uma frase inteira para o shell executar; com
# `subprocess.run`, voce entrega uma lista organizada com o nome do comando e
# cada flag separada, tendo mais controle sobre o processo.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Importacoes (`import`):
# - `import os`: importa o modulo padrao `os` para interacao com o sistema
#   operacional.
# - `import subprocess`: importa o modulo padrao `subprocess` para criar e
#   gerenciar processos externos.
#
# --- Exercicio 1 (`os.system`):
# - `os.system("ls")`: chama `system(...)` do modulo `os` passando uma
#   string (`"ls"`) para executar o comando `ls` no shell do sistema.
#
# --- Exercicios 2, 3 e 4 (`subprocess.run` com lista de argumentos):
# - `subprocess.run(["ls"])`: passa uma lista (`list`, criada com colchetes
#   `[...]`) contendo o comando `"ls"` para `subprocess.run(...)`.
# - `subprocess.run(["ls","-l"])`: passa o comando `"ls"` e a opcao `"-l"`
#   (listagem longa com permissoes, dono, tamanho e data) como itens
#   separados da lista.
# - `subprocess.run(["ls","-l","README.md"])`: adiciona o nome do arquivo
#   `"README.md"` como terceiro item da lista para exibir detalhes apenas
#   desse arquivo.
#
# --- Exercicio 5 (`uname -a` usando variaveis e f-string):
# - `command="uname"` e `commandArgument="-a"`: guardam o comando e o
#   argumento em variaveis de string (`str`) via operador `=`.
# - `print(f'Gathering system information with command: {command} {commandArgument}')`:
#   usa f-string (`f'...'`) com chaves `{}` para montar e exibir a mensagem
#   no terminal via `print(...)`.
# - `subprocess.run([command,commandArgument])`: monta a lista com as
#   variaveis `command` e `commandArgument` e executa `uname -a`.
#
# --- Exercicio 6 (`ps -x` usando variaveis e f-string):
# - `command="ps"` e `commandArgument="-x"`: atualizam as variaveis de string
#   para consultar processos do usuario atual.
# - `print(f'Gathering active process information with command: {command} {commandArgument}')`:
#   exibe a mensagem informativa antes de rodar o comando.
# - `subprocess.run([command,commandArgument])`: executa `ps -x` e envia a
#   tabela de processos para o terminal.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `if` / `else`: estruturas condicionais para testar condicoes e escolher
#   caminhos.
# - `for` / `while`: lacos de repeticao para iterar colecoes ou repetir
#   enquanto uma condicao for verdadeira.
# - indentacao (recuo de bloco): todas as linhas ficam no nivel inicial (sem
#   recuo), pois nao ha blocos `def`, `if`, `for` ou `while` neste script.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: os modulos `os` e `subprocess` entram via `import`, e os
#    nomes de comandos, flags e arquivos (`"ls"`, `"-l"`, `"README.md"`,
#    `"uname"`, `"-a"`, `"ps"`, `"-x"`) entram como strings ou listas em
#    `os.system(...)` e `subprocess.run(...)`.
# 2) O que muda no meio do caminho: `os.system` envia a string ao shell;
#    `subprocess.run` recebe a lista de argumentos e inicia o processo filho
#    correspondente, enquanto as f-strings interpolam `command` e
#    `commandArgument` dentro das mensagens de `print(...)`.
# 3) O que sai como resultado: a saida padrao dos comandos externos (`ls`,
#    `uname`, `ps`) e as mensagens de `print(...)` aparecem no terminal.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Passar string unica em vez de lista em `subprocess.run`: passar
#   `subprocess.run("ls -l")` sem lista ou `shell=True` pode fazer o Python
#   procurar um executavel literal chamado `"ls -l"` e levantar
#   `FileNotFoundError`.
# - Arquivo alvo inexistente em `ls -l README.md`: se `README.md` nao existir
#   na pasta atual, o `ls` imprime erro de arquivo nao encontrado no terminal.
# - Confiar em `os.system` para entradas externas ou fluxos complexos:
#   `subprocess.run([...])` e mais seguro e flexivel que `os.system(...)`.
# - Confundir `=` com `==`: `=` atribui valor a variaveis; `==` compara
#   igualdade.
# - Errar nomes ou aspas nas strings de comando: falta de aspas faz o Python
#   tratar o texto como nome de variavel e gerar `NameError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar `python3 sys-administrador.py` em um diretorio contendo
# `README.md`, o terminal exibe as saidas de `ls`, `ls -l`, `ls -l README.md`,
# `uname -a` e `ps -x`, por exemplo:
#
# sys-administrador.py  README.md
# ...
# -rw-r--r-- 1 ec2-user ec2-user 569 Apr  6 02:17 README.md
# Gathering system information with command: uname -a
# Linux ... x86_64 GNU/Linux
# Gathering active process information with command: ps -x
#   PID TTY      STAT   TIME COMMAND
# ...


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: shows how to run system/Bash commands from Python
# using the `os` module (`os.system`) and the `subprocess` module
# (`subprocess.run`). It lists directory entries, runs a long listing
# (`ls -l`), inspects a specific file (`ls -l README.md`), gathers system
# details (`uname -a`), and lists active user processes (`ps -x`).
#
# Everyday analogy: think of having a helper type commands for you. With
# `os.system`, you hand over a single command string; with `subprocess.run`,
# you pass a list separating the command and each argument, giving cleaner
# process control.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Imports (`import`):
# - `import os`: imports the built-in `os` module for operating system
#   functions.
# - `import subprocess`: imports the built-in `subprocess` module for
#   spawning and managing external processes.
#
# --- Exercise 1 (`os.system`):
# - `os.system("ls")`: calls `system(...)` from `os` with the string `"ls"`
#   to execute the `ls` command through the shell.
#
# --- Exercises 2, 3, and 4 (`subprocess.run` with argument lists):
# - `subprocess.run(["ls"])`: passes a list (`list`, created with square
#   brackets `[...]`) containing `"ls"` to `subprocess.run(...)`.
# - `subprocess.run(["ls","-l"])`: passes `"ls"` and the `"-l"` flag (long
#   listing format with permissions, owner, size, and timestamp) as separate
#   list elements.
# - `subprocess.run(["ls","-l","README.md"])`: adds `"README.md"` as the
#   third list item to list details for that specific file.
#
# --- Exercise 5 (`uname -a` with variables and f-string):
# - `command="uname"` and `commandArgument="-a"`: store the command and flag
#   in string variables (`str`) using assignment `=`.
# - `print(f'Gathering system information with command: {command} {commandArgument}')`:
#   uses an f-string (`f'...'`) with `{}` braces to format and print the
#   status message via `print(...)`.
# - `subprocess.run([command,commandArgument])`: builds the list from
#   `command` and `commandArgument` and runs `uname -a`.
#
# --- Exercise 6 (`ps -x` with variables and f-string):
# - `command="ps"` and `commandArgument="-x"`: update the string variables
#   to inspect active processes for the current user.
# - `print(f'Gathering active process information with command: {command} {commandArgument}')`:
#   prints a descriptive message before running the command.
# - `subprocess.run([command,commandArgument])`: runs `ps -x` and outputs
#   the process list to the terminal.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send a value back to the
#   caller.
# - `if` / `else`: conditional statements used to test conditions and choose
#   branches.
# - `for` / `while`: loop constructs for iterating over collections or
#   repeating while a condition holds.
# - block indentation: all statements sit at top level (no leading spaces)
#   because there are no `def`, `if`, `for`, or `while` blocks here.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `os` and `subprocess` enter via `import`, and command
#    names, flags, and filenames (`"ls"`, `"-l"`, `"README.md"`, `"uname"`,
#    `"-a"`, `"ps"`, `"-x"`) enter as strings or lists into `os.system(...)`
#    and `subprocess.run(...)`.
# 2) What changes along the way: `os.system` passes the string to the shell;
#    `subprocess.run` takes the argument list and runs the target program,
#    while f-strings insert `command` and `commandArgument` into `print(...)`
#    messages.
# 3) What comes out as result: output from the external commands (`ls`,
#    `uname`, `ps`) and `print(...)` messages appear in the terminal.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Passing a single string instead of a list to `subprocess.run`: calling
#   `subprocess.run("ls -l")` without a list or `shell=True` can look for a
#   literal binary named `"ls -l"` and raise `FileNotFoundError`.
# - Missing target file in `ls -l README.md`: if `README.md` does not exist
#   in the current directory, `ls` reports that the file cannot be accessed.
# - Preferring `os.system` over `subprocess.run`: `subprocess.run([...])` is
#   safer and more versatile than `os.system(...)`.
# - Confusing `=` with `==`: `=` assigns values to variables; `==` tests
#   equality.
# - Missing quotes around command strings: unquoted words are treated as
#   variable names and raise `NameError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running `python3 sys-administrador.py` in a directory containing
# `README.md` prints output from `ls`, `ls -l`, `ls -l README.md`,
# `uname -a`, and `ps -x`, such as:
#
# sys-administrador.py  README.md
# ...
# -rw-r--r-- 1 ec2-user ec2-user 569 Apr  6 02:17 README.md
# Gathering system information with command: uname -a
# Linux ... x86_64 GNU/Linux
# Gathering active process information with command: ps -x
#   PID TTY      STAT   TIME COMMAND
# ...

import os
import subprocess

os.system("ls")
subprocess.run(["ls"])
subprocess.run(["ls", "-l"])
subprocess.run(["ls", "-l", "README.md"])

command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])