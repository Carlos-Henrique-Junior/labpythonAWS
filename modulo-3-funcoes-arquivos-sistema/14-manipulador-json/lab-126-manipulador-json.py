# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: organiza o projeto em dois arquivos Python
# (`jsonFileHandler.py` e `calc_weight_json.py`) mais o arquivo de dados
# `files/insulin.json`. O modulo `jsonFileHandler` le e interpreta o arquivo
# JSON com seguranca usando `try/except`; o programa principal
# `calc_weight_json.py` importa esse modulo, valida se os dados vieram
# preenchidos, extrai as cadeias de insulina, os pesos dos aminoacidos e o
# peso real de referencia, calcula o peso molecular aproximado e exibe o
# percentual de erro.
#
# Analogia do dia a dia: e como guardar a receita e a tabela de pesos num
# arquivo estruturado (`insulin.json`), criar um assistente especializado
# (`jsonFileHandler.py`) que abre a gaveta sem quebrar se houver falha e
# usar o programa principal (`calc_weight_json.py`) para fazer as contas.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Modulo `jsonFileHandler.py`:
# - `import json`: importa o modulo padrao `json` para converter texto JSON em
#   estruturas do Python (como dicionarios e listas) via `json.load(...)`.
# - `def readJsonFile(fileName):`: `def` define uma funcao chamada
#   `readJsonFile` que recebe o parametro `fileName`. Os dois-pontos `:`
#   abrem o corpo indentado da funcao.
# - `    data = ""`: inicializa uma variavel de texto (`str`) vazia dentro da
#   funcao para armazenar o conteudo lido (ou permanecer `""` se falhar).
# - `    try:`: inicia um bloco de tentativa (`try`) para executar operacoes
#   de arquivo que podem gerar erro.
# - `        with open(fileName) as json_file:`: indentada mais 4 espacos,
#   abre `fileName` e garante o fechamento automatico do arquivo ao sair do
#   bloco `with`.
# - `            data = json.load(json_file)`: indentada mais 4 espacos dentro
#   do `with`, le o JSON de `json_file` e converte em dicionario Python.
# - `    except IOError:`: captura erros de entrada/saida (como arquivo
#   inexistente ou sem permissao) sem encerrar o programa abruptamente.
# - `        print("Could not read file")`: exibe mensagem de aviso no
#   terminal caso ocorra `IOError`.
# - `    return data`: `return` devolve `data` (o dicionario carregado ou `""`)
#   para quem chamou `readJsonFile(...)`.
#
# --- Programa principal `calc_weight_json.py`:
# - `import jsonFileHandler`: importa o modulo local `jsonFileHandler.py`
#   para usar suas funcoes.
# - `data = jsonFileHandler.readJsonFile('files/insulin.json')`: chama a
#   funcao passando o caminho `'files/insulin.json'` e guarda o retorno em
#   `data`.
# - `if data != "" :`: testa se `data` e diferente de `""` (`!=` significa
#   "diferente de"). Se houver dados validos, executa o bloco indentado
#   abaixo.
# - `    bInsulin = data['molecules']['bInsulin']` e
#   `    aInsulin = data['molecules']['aInsulin']`: acessa chaves aninhadas
#   dentro de dicionarios usando colchetes `['molecules']['bInsulin']`.
# - `    insulin = bInsulin + aInsulin`: concatena (`+`) as duas cadeias em
#   `insulin`.
# - `    molecularWeightInsulinActual = data['molecularWeightInsulinActual']`:
#   recupera o valor de referencia (`float`) do JSON.
# - `    print(...)`: exibe as cadeias, o peso real, o peso aproximado e o
#   percentual de erro usando `+` e `str(...)` para converter numeros em
#   texto.
# - `    aaWeights = data['weights']`: obtem o dicionario com os pesos de
#   cada aminoacido.
# - `    aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in [...]})`:
#   usa dictionary comprehension e `.upper().count(x)` para contar cada
#   aminoacido em `float`.
# - `    molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in [...]}.values())`:
#   multiplica contagem por peso, pega `.values()` e soma com `sum(...)`.
# - `else:`: ramo alternativo executado quando `data` esta vazio (`""`).
# - `    print("Error. Exiting program")`: informa a falha ao carregar os
#   dados.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `while`: laco condicional que repete enquanto uma condicao for verdadeira
#   (aqui `for` aparece apenas dentro de dictionary comprehensions).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o caminho `'files/insulin.json'` entra em
#    `jsonFileHandler.readJsonFile(...)`, e o arquivo JSON entra do disco via
#    `open(...)` e `json.load(...)`.
# 2) O que muda no meio do caminho: `json.load(...)` transforma o texto JSON
#    em um dicionario Python (`data`). Em `calc_weight_json.py`, se `data != ""`,
#    sao extraidos `bInsulin`, `aInsulin`, `molecularWeightInsulinActual` e
#    `aaWeights`; `bInsulin` e `aInsulin` sao unidos em `insulin`; cada
#    aminoacido e contado como `float` e multiplicado por seu peso; `sum(...)`
#    calcula `molecularWeightInsulin`; e a formula calcula o erro percentual.
# 3) O que sai como resultado: `print(...)` escreve no terminal os valores
#    extraidos, o peso molecular aproximado e o percentual de erro (ou a
#    mensagem de erro caso o arquivo nao seja lido).


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Caminho relativo errado para `files/insulin.json`: `'files/insulin.json'`
#   e buscado a partir da pasta atual onde voce executa o `python3` (ex.:
#   `/home/ec2-user/environment`). Se o script e `files/` estiverem em outra
#   pasta, ajustar o caminho ou o diretorio de trabalho evita `IOError`.
# - Usar `json.load` em vez de `json.loads`: `json.load(json_file)` le de um
#   objeto de arquivo aberto; `json.loads(...)` le de uma string ja carregada.
# - Tratar `data != ""` quando `data` e um `dict`: no laboratorio, `data`
#   comeca como `""` e recebe um `dict` se der certo; se falhar antes de
#   atribuir, continua `""`.
# - Esquecer `str(...)` ao concatenar numeros com `+`: concatenar `float`
#   diretamente com string sem `str(...)` gera `TypeError`.
# - Errar a indentacao dentro de `def`, `try`, `except`, `with`, `if` ou
#   `else`: recuo incorreto causa `IndentationError` ou muda qual bloco
#   executa.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Com `files/insulin.json` na pasta `files/` e rodando
# `python3 calc_weight_json.py`, a saida no terminal sera:
#
# bInsulin: fvnqhlcgshlvealylvcgergffytpkt
# aInsulin: giveqcctsicslyqlenycn
# molecularWeightInsulinActual: 5807.63
# The rough molecular weight of insulin: 6696.420000000001
# Percent error: 15.30383306099047


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: organizes the lab across two Python files
# (`jsonFileHandler.py` and `calc_weight_json.py`) plus the JSON data file
# `files/insulin.json`. The `jsonFileHandler` module reads and parses the
# JSON file safely with `try/except`; the main program `calc_weight_json.py`
# imports it, verifies the returned data is not empty, extracts the insulin
# chains, amino acid weights, and actual reference weight, calculates the
# rough molecular weight, and prints the percent error.
#
# Everyday analogy: think of keeping the sequence data and weight table in a
# structured file (`insulin.json`), building a helper module
# (`jsonFileHandler.py`) that opens it safely when errors happen, and using
# the main script (`calc_weight_json.py`) to run the calculations.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Module `jsonFileHandler.py`:
# - `import json`: imports the built-in `json` module to parse JSON text
#   into Python objects (such as dicts and lists) via `json.load(...)`.
# - `def readJsonFile(fileName):`: `def` defines a function named
#   `readJsonFile` taking the `fileName` parameter. The colon `:` begins the
#   indented function body.
# - `    data = ""`: initializes a local empty string (`str`) variable to hold
#   loaded data (or remain `""` if reading fails).
# - `    try:`: starts a `try` block for file operations that may fail.
# - `        with open(fileName) as json_file:`: indented 4 more spaces, opens
#   `fileName` and automatically closes it when exiting the `with` block.
# - `            data = json.load(json_file)`: indented 4 more spaces inside
#   `with`, parses the JSON stream from `json_file` into a Python dictionary.
# - `    except IOError:`: catches input/output errors (such as a missing
#   file) so the program does not crash with an unhandled traceback.
# - `        print("Could not read file")`: prints an error message if an
#   `IOError` occurs.
# - `    return data`: `return` sends `data` (the parsed dictionary or `""`)
#   back to the caller of `readJsonFile(...)`.
#
# --- Main script `calc_weight_json.py`:
# - `import jsonFileHandler`: imports the local `jsonFileHandler.py` module
#   so its functions can be called.
# - `data = jsonFileHandler.readJsonFile('files/insulin.json')`: calls
#   `readJsonFile` with `'files/insulin.json'` and stores the result in
#   `data`.
# - `if data != "" :`: tests whether `data` is not equal to `""` (`!=` means
#   "not equal to"). When true, runs the indented block below.
# - `    bInsulin = data['molecules']['bInsulin']` and
#   `    aInsulin = data['molecules']['aInsulin']`: accesses nested dictionary
#   keys using square brackets `['molecules']['bInsulin']`.
# - `    insulin = bInsulin + aInsulin`: concatenates (`+`) both chains into
#   `insulin`.
# - `    molecularWeightInsulinActual = data['molecularWeightInsulinActual']`:
#   reads the reference molecular weight (`float`) from `data`.
# - `    print(...)`: prints the chains, actual weight, rough molecular
#   weight, and percent error using `+` and `str(...)` to convert numbers to
#   strings.
# - `    aaWeights = data['weights']`: retrieves the dictionary of amino acid
#   weights.
# - `    aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in [...]})`:
#   uses a dictionary comprehension and `.upper().count(x)` to count each
#   amino acid as a `float`.
# - `    molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in [...]}.values())`:
#   multiplies each count by its weight, takes `.values()`, and sums them with
#   `sum(...)`.
# - `else:`: fallback branch when `data` is empty (`""`).
# - `    print("Error. Exiting program")`: notifies that data loading failed.
#
# --- Terms from your structure not used in this code:
# - `while`: conditional loop that repeats while a condition remains true
#   (`for` appears only inside dictionary comprehensions here).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `'files/insulin.json'` is passed to
#    `jsonFileHandler.readJsonFile(...)`, and the JSON file is read from disk
#    via `open(...)` and `json.load(...)`.
# 2) What changes along the way: `json.load(...)` parses JSON text into a
#    Python dictionary (`data`). In `calc_weight_json.py`, if `data != ""`,
#    `bInsulin`, `aInsulin`, `molecularWeightInsulinActual`, and `aaWeights`
#    are extracted; `bInsulin` and `aInsulin` are joined into `insulin`; each
#    amino acid is counted as a `float` and multiplied by its weight;
#    `sum(...)` computes `molecularWeightInsulin`; and the error formula computes
#    percent error.
# 3) What comes out as result: `print(...)` writes the extracted fields, rough
#    molecular weight, and percent error to standard output (terminal) (or the
#    error message if reading failed).


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Wrong relative path for `files/insulin.json`: `'files/insulin.json'` is
#   resolved relative to the current working directory where `python3` runs
#   (such as `/home/ec2-user/environment`). Running from another folder can
#   trigger `IOError` unless paths match.
# - Using `json.load` vs `json.loads`: `json.load(json_file)` reads from an
#   open file object, whereas `json.loads(...)` parses a JSON string.
# - Checking `data != ""` when `data` is a `dict`: in the lab pattern, `data`
#   starts as `""` and becomes a `dict` on success, staying `""` on failure.
# - Forgetting `str(...)` when concatenating numbers with `+`: concatenating a
#   `float` directly with a string without `str(...)` raises `TypeError`.
# - Indentation errors inside `def`, `try`, `except`, `with`, `if`, or
#   `else`: mismatched indentation raises `IndentationError` or changes block
#   membership.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# With `files/insulin.json` inside `files/` and running
# `python3 calc_weight_json.py`, the terminal prints:
#
# bInsulin: fvnqhlcgshlvealylvcgergffytpkt
# aInsulin: giveqcctsicslyqlenycn
# molecularWeightInsulinActual: 5807.63
# The rough molecular weight of insulin: 6696.420000000001
# Percent error: 15.30383306099047


# --- Arquivo 1: jsonFileHandler.py ---
import json


def readJsonFile(fileName):
    data = ""
    try:
        with open(fileName) as json_file:
            data = json.load(json_file)
    except IOError:
        print("Could not read file")
    return data


# --- Arquivo 2: calc_weight_json.py ---
import jsonFileHandler

data = jsonFileHandler.readJsonFile('files/insulin.json')

if data != "":
    bInsulin = data['molecules']['bInsulin']
    aInsulin = data['molecules']['aInsulin']
    insulin = bInsulin + aInsulin
    molecularWeightInsulinActual = data['molecularWeightInsulinActual']
    print('bInsulin: ' + bInsulin)
    print('aInsulin: ' + aInsulin)
    print('molecularWeightInsulinActual: ' + str(molecularWeightInsulinActual))

    # Calculating the molecular weight of insulin
    # Getting a list of the amino acid (AA) weights
    aaWeights = data['weights']
    # Count the number of each amino acids
    aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in ['A', 'C',
    'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T',
    'V', 'W', 'Y']})
    # Multiply the count by the weights
    molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in
    ['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R',
    'S', 'T', 'V', 'W', 'Y']}.values())
    print("The rough molecular weight of insulin: " +
    str(molecularWeightInsulin))
    print("Percent error: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))
else:
    print("Error. Exiting program")