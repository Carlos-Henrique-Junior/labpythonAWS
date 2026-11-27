# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: apresenta as quatro versoes com bugs da cifra de
# Cesar (Bugs #1, #2, #3 e #4) do laboratorio de depuracao, com cada falha
# corrigida dentro da funcao correspondente e agrupadas na execucao
# principal. Os quatro problemas tratados sao:
# - Bug #1: somar `int` (`position`) com `str` (`cipherKey`) sem converter
#   `cipherKey` para `int`, gerando `TypeError`.
# - Bug #2: nao converter `message` para maiusculas com `.upper()`, deixando
#   letras minusculas fora de `alphabet` (`"A".."Z"`).
# - Bug #3: passar `cipherKey` positivo em vez de `decryptKey` negativo
#   dentro de `decryptMessage`.
# - Bug #4: imprimir `{myEncryptedMessage}` na linha de `Decrypted Message`
#   em vez de `{myDecryptedMessage}`.
#
# Analogia do dia a dia: e como inspecionar quatro copias de uma mesma
# maquina de codificar mensagens. Em cada copia ha uma peca montada do jeito
# errado: somar texto e numero, esquecer de por as letras em caixa alta,
# andar para frente na hora de voltar ou ler a variavel errada na impressao
# final.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Funcoes base da cifra de Cesar:
# - `def getDoubleAlphabet(alphabet):`: `def` define uma funcao que recebe
#   `alphabet`. Os dois-pontos `:` iniciam o bloco recuado (4 espacos).
# - `    doubleAlphabet = alphabet + alphabet`: concatena (`+`) a string
#   `alphabet` com ela mesma e salva em `doubleAlphabet`.
# - `    return doubleAlphabet`: `return` devolve `doubleAlphabet` a quem
#   chamou a funcao.
# - `def getMessage():`: define funcao sem parametros que le uma linha com
#   `input(...)` e a devolve com `return`.
# - `def getCipherKey():`: define funcao sem parametros que le a chave de
#   deslocamento com `input(...)` e a devolve como `str`.
# - `def encryptMessage(message, cipherKey, alphabet):`: define a funcao de
#   cifragem com tres parametros.
# - `    encryptedMessage = ""` e `    uppercaseMessage = message.upper()`:
#   inicializa `encryptedMessage` vazia e converte `message` para maiusculas
#   com `.upper()` (correcao do Bug #2).
# - `    for currentCharacter in uppercaseMessage:`: laco `for` que percorre
#   cada caractere `currentCharacter` de `uppercaseMessage`.
# - `        position = alphabet.find(currentCharacter)`: busca o indice de
#   `currentCharacter` em `alphabet` usando `.find(...)`.
# - `        newPosition = position + int(cipherKey)`: converte `cipherKey`
#   para inteiro (`int(...)`) antes de somar a `position` (correcao do
#   Bug #1).
# - `        if currentCharacter in alphabet:`: condicional `if` que testa se
#   `currentCharacter` pertence a `alphabet` via `in`.
# - `            encryptedMessage = encryptedMessage + alphabet[newPosition]`:
#   acessa o caractere deslocado via colchetes `[newPosition]` e concatena
#   com `+`.
# - `        else:`: ramo alternativo quando `currentCharacter` nao esta em
#   `alphabet` (ex.: espacos ou `!`).
# - `            encryptedMessage = encryptedMessage + currentCharacter`: mantém
#   o caractere original sem deslocar.
# - `    return encryptedMessage`: devolve a mensagem criptografada.
# - `def decryptMessage(message, cipherKey, alphabet):`: define a funcao de
#   descriptografia.
# - `    decryptKey = -1 * int(cipherKey)`: calcula a chave negativa para
#   desfazer o deslocamento.
# - `    return encryptMessage(message, decryptKey, alphabet)`: passa
#   `decryptKey` (e nao `cipherKey` positivo, corrigindo o Bug #3) para
#   `encryptMessage(...)`.
#
# --- Execucao dos 4 exercicios e chamada principal:
# - `def run_bug_1()`, `def run_bug_2()`, `def run_bug_3()`, `def run_bug_4()`:
#   executam cada exercicio com a correcao aplicada e imprimem os valores
#   com `print(...)` e f-strings `f'...'`. Em `run_bug_4()`,
#   `print(f'Decrypted Message: {myDecryptedMessage}')` exibe a mensagem
#   descriptografada (correcao do Bug #4).
# - `def runCaesarCipherProgram():`: chama em sequencia `run_bug_1()` ate
#   `run_bug_4()`.
# - `runCaesarCipherProgram()`: chamada no nivel principal (sem recuo) que
#   inicia o programa.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `while`: laco condicional que repete enquanto uma condicao for verdadeira
#   (aqui e usado apenas `for` para percorrer caracteres).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o alfabeto `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"`, a mensagem e a
#    chave digitadas via `input(...)` em cada exercicio.
# 2) O que muda no meio do caminho: `getDoubleAlphabet` dobra o alfabeto.
#    `encryptMessage` converte a mensagem para maiusculas com `.upper()`,
#    converte `cipherKey` com `int(...)`, calcula `newPosition` e monta
#    `encryptedMessage`. `decryptMessage` usa `decryptKey = -1 * int(cipherKey)`
#    e chama `encryptMessage` para voltar ao texto original.
# 3) O que sai como resultado: `print(...)` escreve no terminal os alfabetos,
#    entradas, `Encrypted Message` e `Decrypted Message` de cada exercicio.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Somar `int` e `str` com `+` (Bug #1): `position + cipherKey` sem
#   `int(cipherKey)` gera `TypeError`.
# - Esquecer `.upper()` em `message` (Bug #2): letras minusculas como `s` ou
#   `t` nao aparecem em `alphabet` (`"A".."Z"`), entao `alphabet.find(...)`
#   retorna `-1` e o `else` deixa a letra sem criptografar.
# - Passar `cipherKey` em vez de `decryptKey` em `decryptMessage` (Bug #3):
#   desloca para frente novamente em vez de reverter a cifra.
# - Imprimir a variavel errada no `print` final (Bug #4): exibir
#   `{myEncryptedMessage}` na linha de `Decrypted Message` faz parecer que
#   a descriptografia falhou mesmo quando `myDecryptedMessage` esta correta.
# - Errar a indentacao: recuo inconsistente dentro de `def`, `for`, `if` ou
#   `else` gera `IndentationError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao rodar o programa e informar a mensagem `AWS Restart rocks!` e a chave `2`
# em cada etapa, cada exercicio exibe a mensagem criptografada e a
# descriptografada corretamente:
#
# Please enter a message to encrypt: AWS Restart rocks!
# AWS Restart rocks!
# Please enter a chave (whole number from 1-25): 2
# 2
# Encrypted Message: CYU TGUVCTV TQEMU!
# Decrypted Message: AWS RESTART ROCKS!


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: presents the four buggy Caesar cipher versions (Bugs
# #1, #2, #3, and #4) from the debugging lab, with each fix applied in its
# corresponding function and run together from the main entry point. The
# four issues covered are:
# - Bug #1: adding an `int` (`position`) and a `str` (`cipherKey`) without
#   casting `cipherKey` via `int`, raising `TypeError`.
# - Bug #2: forgetting `.upper()` on `message`, leaving lowercase letters out
#   of `alphabet` (`"A".."Z"`).
# - Bug #3: passing positive `cipherKey` instead of negative `decryptKey`
#   inside `decryptMessage`.
# - Bug #4: printing `{myEncryptedMessage}` on the `Decrypted Message` line
#   instead of `{myDecryptedMessage}`.
#
# Everyday analogy: think of inspecting four copies of a cipher machine. Each
# copy has one miswired part: adding text and numbers, forgetting to uppercase
# letters, stepping forward when decrypting, or reading the wrong variable in
# the final printout.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Core Caesar cipher functions:
# - `def getDoubleAlphabet(alphabet):`: `def` defines a function accepting
#   `alphabet`. The colon `:` starts the indented block (4 spaces).
# - `    doubleAlphabet = alphabet + alphabet`: concatenates (`+`) `alphabet`
#   with itself and stores it in `doubleAlphabet`.
# - `    return doubleAlphabet`: `return` sends `doubleAlphabet` back to the
#   caller.
# - `def getMessage():`: defines a parameterless function that reads user
#   input via `input(...)` and returns it.
# - `def getCipherKey():`: defines a parameterless function that reads the
#   shift key via `input(...)` and returns it as a `str`.
# - `def encryptMessage(message, cipherKey, alphabet):`: defines the
#   encryption function with three parameters.
# - `    encryptedMessage = ""` and `    uppercaseMessage = message.upper()`:
#   initializes `encryptedMessage` as empty and uppercases `message` with
#   `.upper()` (fixing Bug #2).
# - `    for currentCharacter in uppercaseMessage:`: `for` loop iterating over
#   each `currentCharacter` in `uppercaseMessage`.
# - `        position = alphabet.find(currentCharacter)`: finds the index of
#   `currentCharacter` in `alphabet` via `.find(...)`.
# - `        newPosition = position + int(cipherKey)`: casts `cipherKey` to
#   an integer (`int(...)`) before adding to `position` (fixing Bug #1).
# - `        if currentCharacter in alphabet:`: `if` check testing whether
#   `currentCharacter` is in `alphabet` using `in`.
# - `            encryptedMessage = encryptedMessage + alphabet[newPosition]`:
#   indexes `alphabet` at `newPosition` with square brackets `[newPosition]`
#   and concatenates with `+`.
# - `        else:`: fallback branch when `currentCharacter` is not in
#   `alphabet` (such as spaces or `!`).
# - `            encryptedMessage = encryptedMessage + currentCharacter`: keeps
#   the character unchanged.
# - `    return encryptedMessage`: returns the encrypted text.
# - `def decryptMessage(message, cipherKey, alphabet):`: defines the
#   decryption function.
# - `    decryptKey = -1 * int(cipherKey)`: computes the negative shift key
#   to reverse encryption.
# - `    return encryptMessage(message, decryptKey, alphabet)`: passes
#   `decryptKey` (instead of positive `cipherKey`, fixing Bug #3) into
#   `encryptMessage(...)`.
#
# --- Four exercise runners and main call:
# - `def run_bug_1()`, `def run_bug_2()`, `def run_bug_3()`, `def run_bug_4()`:
#   run each exercise with its fix applied and print outputs via `print(...)`
#   and f-strings `f'...'`. In `run_bug_4()`,
#   `print(f'Decrypted Message: {myDecryptedMessage}')` prints the decrypted
#   variable (fixing Bug #4).
# - `def runCaesarCipherProgram():`: calls `run_bug_1()` through
#   `run_bug_4()` in order.
# - `runCaesarCipherProgram()`: top-level call (no indentation) that starts
#   execution.
#
# --- Terms from your structure not used in this code:
# - `while`: conditional loop that repeats while a condition remains true
#   (only `for` is used here to iterate over characters).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"`, plus the message and key
#    entered via `input(...)` in each exercise.
# 2) What changes along the way: `getDoubleAlphabet` builds the doubled
#    alphabet. `encryptMessage` uppercases input with `.upper()`, casts
#    `cipherKey` with `int(...)`, computes `newPosition`, and builds
#    `encryptedMessage`. `decryptMessage` computes `decryptKey = -1 * int(cipherKey)`
#    and calls `encryptMessage` to recover the plaintext.
# 3) What comes out as result: `print(...)` outputs the alphabets, inputs,
#    `Encrypted Message`, and `Decrypted Message` for each exercise to the
#    terminal.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Adding `int` and `str` with `+` (Bug #1): `position + cipherKey` without
#   `int(cipherKey)` raises `TypeError`.
# - Forgetting `.upper()` on `message` (Bug #2): lowercase letters such as
#   `s` or `t` are not found in `alphabet` (`"A".."Z"`), so `.find(...)`
#   returns `-1` and `else` leaves them unshifted.
# - Passing `cipherKey` instead of `decryptKey` in `decryptMessage` (Bug #3):
#   shifts forward again instead of reversing the cipher.
# - Printing the wrong variable on the final line (Bug #4): printing
#   `{myEncryptedMessage}` for `Decrypted Message` makes decryption look
#   broken even when `myDecryptedMessage` holds the decrypted text.
# - Indentation errors: inconsistent spaces inside `def`, `for`, `if`, or
#   `else` raise `IndentationError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running the program and entering message `AWS Restart rocks!` with key `2`
# for each step prints both the encrypted and decrypted messages cleanly:
#
# Please enter a message to encrypt: AWS Restart rocks!
# AWS Restart rocks!
# Please enter a chave (whole number from 1-25): 2
# 2
# Encrypted Message: CYU TGUVCTV TQEMU!
# Decrypted Message: AWS RESTART ROCKS!


# Double the given alphabet
def getDoubleAlphabet(alphabet):
    doubleAlphabet = alphabet + alphabet
    return doubleAlphabet


# Get a message to encrypt
def getMessage():
    stringToEncrypt = input("Please enter a message to encrypt: ")
    return stringToEncrypt


# Get a cipher chave
def getCipherKey():
    shiftAmount = input("Please enter a chave (whole number from 1-25): ")
    return shiftAmount


# Encrypt message
def encryptMessage(message, cipherKey, alphabet):
    encryptedMessage = ""
    uppercaseMessage = ""
    uppercaseMessage = message.upper()
    for currentCharacter in uppercaseMessage:
        position = alphabet.find(currentCharacter)
        newPosition = position + int(cipherKey)
        if currentCharacter in alphabet:
            encryptedMessage = encryptedMessage + alphabet[newPosition]
        else:
            encryptedMessage = encryptedMessage + currentCharacter
    return encryptedMessage


# Decrypt message
def decryptMessage(message, cipherKey, alphabet):
    decryptKey = -1 * int(cipherKey)
    return encryptMessage(message, decryptKey, alphabet)


def _run_exercise(exercise_label):
    myAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(f"[{exercise_label}] Alphabet: {myAlphabet}")
    myAlphabet2 = getDoubleAlphabet(myAlphabet)
    print(f"[{exercise_label}] Alphabet2: {myAlphabet2}")
    myMessage = getMessage()
    print(myMessage)
    myCipherKey = getCipherKey()
    print(myCipherKey)
    myEncryptedMessage = encryptMessage(myMessage, myCipherKey, myAlphabet2)
    print(f"Encrypted Message: {myEncryptedMessage}")
    myDecryptedMessage = decryptMessage(myEncryptedMessage, myCipherKey, myAlphabet2)
    print(f"Decrypted Message: {myDecryptedMessage}")


# Exercise 1: Caesar Cipher Program Bug #1 (fixed int(cipherKey))
def run_bug_1():
    _run_exercise("Bug #1")


# Exercise 2: Caesar Cipher Program Bug #2 (fixed message.upper())
def run_bug_2():
    _run_exercise("Bug #2")


# Exercise 3: Caesar Cipher Program Bug #3 (fixed decryptKey argument)
def run_bug_3():
    _run_exercise("Bug #3")


# Exercise 4: Caesar Cipher Program Bug #4 (fixed myDecryptedMessage print)
def run_bug_4():
    _run_exercise("Bug #4")


# Main program logic
def runCaesarCipherProgram():
    run_bug_1()
    run_bug_2()
    run_bug_3()
    run_bug_4()


# Main logic
runCaesarCipherProgram()