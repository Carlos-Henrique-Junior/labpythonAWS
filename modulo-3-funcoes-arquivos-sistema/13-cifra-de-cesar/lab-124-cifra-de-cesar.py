# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: implementa uma cifra de Cesar usando funcoes
# definidas pelo usuario (`def`) e `return`. Ele duplica o alfabeto para
# permitir deslocamentos, pede uma mensagem e uma chave numerica (1 a 25) ao
# usuario, criptografa deslocando cada letra pelo valor da chave,
# descriptografa reutilizando a mesma logica com chave negativa e imprime os
# resultados no console ao chamar `runCaesarCipherProgram()`.
#
# Analogia do dia a dia: imagine uma regua deslizante com o alfabeto escrito
# duas vezes em sequencia (`ABC...ZABC...Z`). Voce escolhe um passo (`key`),
# anda `key` casas para frente para esconder cada letra e, na volta, anda `key`
# casas para tras para revelar a mensagem original.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Exercicio 1 (`getDoubleAlphabet`):
# - `def getDoubleAlphabet(alphabet):`: `def` define uma nova funcao chamada
#   `getDoubleAlphabet` que recebe o parametro `alphabet`. Os dois-pontos `:`
#   abrem o corpo recuado da funcao.
# - `    doubleAlphabet = alphabet + alphabet`: indentada com 4 espacos, junta
#   (`+`) a string `alphabet` com ela mesma e guarda em `doubleAlphabet`.
# - `    return doubleAlphabet`: `return` encerra a funcao e devolve o valor
#   de `doubleAlphabet` para quem chamou `getDoubleAlphabet(...)`.
#
# --- Exercicio 2 (`getMessage`):
# - `def getMessage():`: define a funcao `getMessage` sem parametros.
# - `    stringToEncrypt = input("Please enter a message to encrypt: ")`:
#   exibe a pergunta, pausa e le o texto (`str`) digitado pelo usuario.
# - `    return stringToEncrypt`: devolve a mensagem digitada.
#
# --- Exercicio 3 (`getCipherKey`):
# - `def getCipherKey():`: define a funcao `getCipherKey` sem parametros.
# - `    shiftAmount = input( "Please enter a chave (whole number from 1-25): ")`:
#   le o deslocamento como string (`str`). Mantem `chave` conforme o texto
#   do laboratorio.
# - `    return shiftAmount`: devolve o valor digitado.
#
# --- Exercicio 4 (`encryptMessage`):
# - `def encryptMessage(message, cipherKey, alphabet):`: define a funcao com
#   tres parametros: `message`, `cipherKey` e `alphabet`.
# - `    encryptedMessage = ""` e `    uppercaseMessage = ""`: inicializam
#   strings vazias; em seguida `uppercaseMessage = message.upper()` converte
#   `message` para letras maiusculas usando `.upper()`.
# - `    for currentCharacter in uppercaseMessage:`: laco `for` que percorre
#   cada caractere `currentCharacter` de `uppercaseMessage`.
# - `        position = alphabet.find(currentCharacter)`: indentado com 4
#   espacos dentro do `for`, busca o indice de `currentCharacter` em
#   `alphabet` usando `.find(...)` (retorna `-1` se nao encontrar).
# - `        newPosition = position + int(cipherKey)`: converte `cipherKey`
#   para inteiro (`int(...)`) e soma a `position`.
# - `        if currentCharacter in alphabet:`: condicional `if` que testa se
#   `currentCharacter` pertence a `alphabet` usando `in`.
# - `            encryptedMessage = encryptedMessage + alphabet[newPosition]`:
#   indentado mais 4 espacos dentro do `if`, pega o caractere na posicao
#   `newPosition` usando colchetes `[newPosition]` e concatena com `+`.
# - `        else:`: ramo alternativo se `currentCharacter` nao estiver em
#   `alphabet` (ex.: espaco ou pontuacao).
# - `            encryptedMessage = encryptedMessage + currentCharacter`: mantém
#   o caractere original sem deslocar.
# - `    return encryptedMessage`: apos o `for`, devolve a mensagem cifrada.
#
# --- Exercicio 5 (`decryptMessage`):
# - `def decryptMessage(message, cipherKey, alphabet):`: define a funcao de
#   descriptografia.
# - `    decryptKey = -1 * int(cipherKey)`: multiplica a chave convertida em
#   `int` por `-1` para inverter o sentido do deslocamento.
# - `    return encryptMessage(message, decryptKey, alphabet)`: chama e
#   retorna o resultado de `encryptMessage(...)` usando `decryptKey`.
#
# --- Exercicio 6 (`runCaesarCipherProgram` e chamada principal):
# - `def runCaesarCipherProgram():`: agrupa o fluxo principal do programa.
#   Dentro dela, variaveis como `myAlphabet`, `myAlphabet2`, `myMessage`,
#   `myCipherKey`, `myEncryptedMessage` e `myDecryptedMessage` recebem os
#   retornos das funcoes e exibem mensagens com `print(...)` e f-strings
#   `f'...'`.
# - `runCaesarCipherProgram()`: chamada da funcao no nivel principal do
#   script (sem recuo). Sem essa linha, as funcoes sao apenas definidas e
#   nada e executado.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `while`: laco condicional que repete enquanto uma condicao for verdadeira
#   (aqui e usado apenas `for` para percorrer os caracteres).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: `myAlphabet` (`"ABCDEFGHIJKLMNOPQRSTUVWXYZ"`) entra em
#    `runCaesarCipherProgram()`, e a mensagem e a chave entram via `input(...)`
#    em `getMessage()` e `getCipherKey()`.
# 2) O que muda no meio do caminho: `getDoubleAlphabet` dobra o alfabeto em
#    `myAlphabet2`. `encryptMessage` coloca a mensagem em maiusculas, acha a
#    posicao de cada letra, soma `int(cipherKey)` e monta `encryptedMessage`
#    (mantendo caracteres fora do alfabeto). `decryptMessage` usa `-1 * int(cipherKey)`
#    e chama `encryptMessage` para voltar ao texto em maiusculas.
# 3) O que sai como resultado: `print(...)` exibe no terminal os alfabetos,
#    as entradas, `Encrypted Message` e `Decypted Message`.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Definir a funcao e esquecer de chama-la (`runCaesarCipherProgram()`): o
#   codigo roda sem erro, mas nao imprime nada se voce nao chamar a funcao.
# - Esquecer `int(cipherKey)`: `input(...)` retorna `str`. Somar `position + cipherKey`
#   sem `int(...)` gera `TypeError`.
# - Chaves fora do intervalo `1-25` com alfabeto duplicado (`52` caracteres):
#   como `alphabet2` tem tamanho `52`, se `position` for alto e a chave for
#   grande, `newPosition` pode sair do limite do indice e gerar `IndexError`.
# - Errar a indentacao: dentro de `def`, `for`, `if` e `else`, cada bloco
#   exige recuo consistente (4 espacos); recuo errado gera `IndentationError`.
# - Confundir `=` com `==`: `=` atribui valor a variaveis; `==` compara
#   igualdade.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Ao executar `python3 caesar-cipher.py` e digitar `new message` e `4`:
#
# Alphabet: ABCDEFGHIJKLMNOPQRSTUVWXYZ
# Alphabet2: ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ
# Please enter a message to encrypt: new message
# new message
# Please enter a chave (whole number from 1-25): 4
# 4
# Encrypted Message: RIA QIWWEKI
# Decypted Message: NEW MESSAGE


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: implements a Caesar cipher using user-defined
# functions (`def`) and `return`. It doubles the alphabet to support
# shifting, prompts the user for a message and a numeric shift key (1 to 25),
# encrypts by shifting each letter by the key, decrypts by reusing the
# encryption logic with a negative key, and prints the results when
# `runCaesarCipherProgram()` is called.
#
# Everyday analogy: picture a sliding ruler with the alphabet written twice
# in a row (`ABC...ZABC...Z`). You pick a step count (`key`), shift `key`
# spots forward to hide each letter, and on the way back shift `key` spots
# backward to recover the original message.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Exercise 1 (`getDoubleAlphabet`):
# - `def getDoubleAlphabet(alphabet):`: `def` defines a new function named
#   `getDoubleAlphabet` accepting the `alphabet` parameter. The colon `:`
#   starts the indented function body.
# - `    doubleAlphabet = alphabet + alphabet`: indented 4 spaces, concatenates
#   (`+`) `alphabet` with itself and stores it in `doubleAlphabet`.
# - `    return doubleAlphabet`: `return` exits the function and sends
#   `doubleAlphabet` back to the caller.
#
# --- Exercise 2 (`getMessage`):
# - `def getMessage():`: defines `getMessage` with no parameters.
# - `    stringToEncrypt = input("Please enter a message to encrypt: ")`:
#   displays the prompt, pauses, and reads the user's input as a string (`str`).
# - `    return stringToEncrypt`: returns the entered message.
#
# --- Exercise 3 (`getCipherKey`):
# - `def getCipherKey():`: defines `getCipherKey` with no parameters.
# - `    shiftAmount = input( "Please enter a chave (whole number from 1-25): ")`:
#   reads the shift amount as a string (`str`). Keeps `chave` to match the lab
#   text.
# - `    return shiftAmount`: returns the entered value.
#
# --- Exercise 4 (`encryptMessage`):
# - `def encryptMessage(message, cipherKey, alphabet):`: defines the function
#   with three parameters: `message`, `cipherKey`, and `alphabet`.
# - `    encryptedMessage = ""` and `    uppercaseMessage = ""`: initialize
#   empty strings; then `uppercaseMessage = message.upper()` converts
#   `message` to uppercase using `.upper()`.
# - `    for currentCharacter in uppercaseMessage:`: `for` loop iterating over
#   each `currentCharacter` in `uppercaseMessage`.
# - `        position = alphabet.find(currentCharacter)`: indented 4 spaces
#   inside `for`, finds the index of `currentCharacter` in `alphabet` via
#   `.find(...)` (returning `-1` if not found).
# - `        newPosition = position + int(cipherKey)`: converts `cipherKey`
#   to an integer (`int(...)`) and adds `position`.
# - `        if currentCharacter in alphabet:`: `if` check testing whether
#   `currentCharacter` is present in `alphabet` using `in`.
# - `            encryptedMessage = encryptedMessage + alphabet[newPosition]`:
#   indented 4 more spaces inside `if`, indexes `alphabet` at `newPosition`
#   using square brackets `[newPosition]` and concatenates with `+`.
# - `        else:`: fallback branch when `currentCharacter` is not in
#   `alphabet` (such as a space or punctuation).
# - `            encryptedMessage = encryptedMessage + currentCharacter`: appends
#   the character unchanged.
# - `    return encryptedMessage`: after the `for` loop, returns the
#   encrypted string.
#
# --- Exercise 5 (`decryptMessage`):
# - `def decryptMessage(message, cipherKey, alphabet):`: defines the decryption
#   function.
# - `    decryptKey = -1 * int(cipherKey)`: multiplies the integer key by `-1`
#   to reverse the shift direction.
# - `    return encryptMessage(message, decryptKey, alphabet)`: calls and
#   returns `encryptMessage(...)` with `decryptKey`.
#
# --- Exercise 6 (`runCaesarCipherProgram` and top-level call):
# - `def runCaesarCipherProgram():`: groups the main workflow. Inside it,
#   `myAlphabet`, `myAlphabet2`, `myMessage`, `myCipherKey`,
#   `myEncryptedMessage`, and `myDecryptedMessage` hold returned values and
#   print status lines via `print(...)` and f-strings `f'...'`.
# - `runCaesarCipherProgram()`: calls the function at top level (no
#   indentation). Without this call, functions are only defined and nothing
#   runs.
#
# --- Terms from your structure not used in this code:
# - `while`: conditional loop that repeats while a condition remains true
#   (only `for` is used here to iterate over characters).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `myAlphabet` (`"ABCDEFGHIJKLMNOPQRSTUVWXYZ"`) enters
#    `runCaesarCipherProgram()`, and user message and key enter via
#    `input(...)` in `getMessage()` and `getCipherKey()`.
# 2) What changes along the way: `getDoubleAlphabet` doubles the alphabet
#    into `myAlphabet2`. `encryptMessage` uppercases the message, looks up each
#    character's position, adds `int(cipherKey)`, and builds
#    `encryptedMessage` (keeping non-alphabet characters as-is).
#    `decryptMessage` computes `-1 * int(cipherKey)` and invokes
#    `encryptMessage` to shift back to uppercase plaintext.
# 3) What comes out as result: `print(...)` writes the alphabets, inputs,
#    `Encrypted Message`, and `Decypted Message` to standard output
#    (terminal).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Defining the function and forgetting `runCaesarCipherProgram()`: the
#   script runs with no error, but nothing prints unless the function is
#   called.
# - Forgetting `int(cipherKey)`: `input(...)` returns `str`. Adding
#   `position + cipherKey` without `int(...)` raises `TypeError`.
# - Large shifts on a 52-character doubled alphabet: if `position` plus the
#   shift exceeds the index range of `alphabet2`, indexing can raise
#   `IndexError`.
# - Indentation mistakes: lines inside `def`, `for`, `if`, and `else` must
#   keep consistent indentation (4 spaces); bad spacing raises
#   `IndentationError`.
# - Confusing `=` with `==`: `=` assigns values to variables; `==` tests
#   equality.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# Running `python3 caesar-cipher.py` and entering `new message` and `4`:
#
# Alphabet: ABCDEFGHIJKLMNOPQRSTUVWXYZ
# Alphabet2: ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ
# Please enter a message to encrypt: new message
# new message
# Please enter a chave (whole number from 1-25): 4
# 4
# Encrypted Message: RIA QIWWEKI
# Decypted Message: NEW MESSAGE

def getDoubleAlphabet(alphabet):
    doubleAlphabet = alphabet + alphabet
    return doubleAlphabet

def getMessage():
    stringToEncrypt = input("Please enter a message to encrypt: ")
    return stringToEncrypt

def getCipherKey():
    shiftAmount = input( "Please enter a chave (whole number from 1-25): ")
    return shiftAmount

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

def decryptMessage(message, cipherKey, alphabet):
    decryptKey = -1 * int(cipherKey)
    return encryptMessage(message, decryptKey, alphabet)

def runCaesarCipherProgram():
    myAlphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(f'Alphabet: {myAlphabet}')
    myAlphabet2 = getDoubleAlphabet(myAlphabet)
    print(f'Alphabet2: {myAlphabet2}')
    myMessage = getMessage()
    print(myMessage)
    myCipherKey = getCipherKey()
    print(myCipherKey)
    myEncryptedMessage = encryptMessage(myMessage, myCipherKey, myAlphabet2)
    print(f'Encrypted Message: {myEncryptedMessage}')
    myDecryptedMessage = decryptMessage(myEncryptedMessage, myCipherKey, myAlphabet2)
    print(f'Decypted Message: {myDecryptedMessage}')

runCaesarCipherProgram()



