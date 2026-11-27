# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: le um arquivo CSV com dados de veiculos
# (`car_fleet.csv`), percorre cada linha, copia os campos para um modelo de
# dicionario (`myVehicle`) usando copia profunda (`copy.deepcopy`), guarda cada
# veiculo dentro de uma lista (`myInventoryList`) e, no final, exibe todas as
# propriedades de cada carro na tela.
#
# Analogia do dia a dia: imagine uma ficha padrao em branco para cada carro
# (`myVehicle`). Voce le uma linha de uma planilha (`car_fleet.csv`), tira uma
# fotocopia limpa dessa ficha (`copy.deepcopy`), preenche os campos de um
# veiculo, coloca a ficha preenchida dentro de uma pasta de arquivo
# (`myInventoryList`) e, no fim, le todas as fichas arquivadas em voz alta.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de executar e serve apenas para leitura humana.
#
# --- Importacoes (`import`):
# - `import csv`: importa o modulo padrao `csv` para ler e escrever arquivos
#   separados por virgula.
# - `import copy`: importa o modulo padrao `copy` para fazer copias de
#   objetos, incluindo `copy.deepcopy(...)`.
#
# --- Dicionario modelo e lista de inventario:
# - `myVehicle = { ... }`: cria um dicionario (`dict`) com pares `chave : valor`
#   padrao para representar um veiculo (`"vin"`, `"make"`, `"model"`, `"year"`,
#   `"range"`, `"topSpeed"`, `"zeroSixty"`, `"mileage"`). Valores iniciais:
#   `"<empty>"` (string), `0` (inteiro `int`) e `0.0` (decimal `float`).
# - `for chave, value in myVehicle.items():`: percorre cada par chave e valor
#   retornado pelo metodo `.items()` do dicionario. A palavra `chave` aqui e o
#   nome da variavel do laco (na traducao do laboratorio, apareceu no lugar de
#   `key`).
# - `print("{} : {}".format(chave,value))`: exibe cada chave e seu valor
#   inicial usando `.format(...)` com `{}` como espacos reservados.
# - `myInventoryList = []`: cria uma lista (`list`) vazia com colchetes `[]`
#   para armazenar os dicionarios de cada carro lido.
#
# --- Leitura do CSV e montagem da lista (`with open`, `if / else`, `for`):
# - `with open('car_fleet.csv') as csvFile:`: `open(...)` abre o arquivo
#   `car_fleet.csv` no disco, e o bloco `with ... as csvFile:` garante que o
#   arquivo sera fechado automaticamente quando o bloco terminar, mesmo se
#   ocorrer erro.
# - `csvReader = csv.reader(csvFile, delimiter=',')`: cria um leitor CSV
#   que separa cada linha usando a virgula `,` como delimitador.
# - `lineCount = 0`: cria um contador iniciado em `0` para saber qual linha do
#   arquivo esta sendo lida.
# - `for row in csvReader:`: percorre cada linha (`row`, devolvida como lista
#   de strings) do arquivo CSV.
# - `if lineCount == 0:`: testa se e a primeira linha (`0`, o cabecalho).
#   `if` executa o bloco indentado abaixo apenas quando a condicao e verdadeira.
#   `==` compara se dois valores sao iguais (diferente de `=`, que atribui).
# - `print(f'Column names are: {", ".join(row)}')`: usa f-string (`f'...'`),
#   que permite colocar expressoes entre `{}` dentro do texto. `", ".join(row)`
#   junta os nomes das colunas separando por virgula e espaco.
# - `lineCount += 1`: soma `1` ao contador (`lineCount = lineCount + 1`).
# - `else:`: define o bloco alternativo que roda quando a condicao do `if` e
#   falsa (ou seja, nas linhas de dados dos carros, onde `lineCount` nao e `0`).
# - `print(f'vin: {row[0]} ...')`: acessa cada coluna da linha atual pelo
#   indice (`row[0]` ate `row[7]`) dentro de uma f-string.
# - `currentVehicle = copy.deepcopy(myVehicle)`: cria uma copia profunda e
#   independente de `myVehicle` na memoria. Sem `deepcopy`, todas as entradas
#   apontariam para o mesmo dicionario e acabariam sobrescritas pelo ultimo
#   carro.
# - `currentVehicle["vin"] = row[0]` (e demais campos ate `row[7]`):
#   preenche cada chave do novo dicionario com o valor lido da linha atual.
#   Nota: valores vindos do `csv.reader` chegam como string (`str`), por isso
#   `row[3]` vira `"2012"` e `row[6]` vira `"4.1"` como texto, a menos que
#   sejam convertidos para `int` ou `float`.
# - `myInventoryList.append(currentVehicle)`: o metodo `.append(...)`
#   adiciona `currentVehicle` ao final da lista `myInventoryList`.
# - `print(f'Processed {lineCount} lines.')`: apos o `for` terminar (voltando
#   a indentacao do bloco `with`), imprime o total de linhas processadas.
#
# --- Impressao final do inventario:
# - `for myCarProperties in myInventoryList:`: laco externo que pega cada
#   dicionario de carro dentro de `myInventoryList`.
# - `    for chave, value in myCarProperties.items():`: laco interno (mais
#   indentado, dentro do primeiro `for`) que percorre cada par chave/valor do
#   carro atual.
# - `        print("{} : {}".format(chave,value))` e
#   `        print("-----")`: exibem cada campo e uma linha separadora.
#   Observacao sobre indentacao aqui: como `print("-----")` esta no mesmo
#   nivel de recuo do `print("{} : {}".format(chave,value))` dentro do laco
#   interno, ele roda apos cada campo, nao apenas uma vez por carro.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o arquivo `car_fleet.csv` entra do disco via `open(...)`,
#    e os modulos `csv` e `copy` entram via `import`.
# 2) O que muda no meio do caminho: `csv.reader` transforma cada linha do CSV
#    em uma lista de textos (`row`). Na linha `0`, imprime o cabecalho; nas
#    linhas seguintes, `copy.deepcopy(myVehicle)` gera um dicionario novo,
#    recebe os campos de `row[0..7]` e e anexado a `myInventoryList` com
#    `.append(...)`. Por fim, dois lacos `for` aninhados leem cada dicionario
#    da lista e cada par chave/valor do dicionario.
# 3) O que sai como resultado: linhas formatadas sao enviadas para a saida
#    padrao (terminal) mostrando os valores iniciais de `myVehicle`, o cabecalho
#    do CSV, cada linha lida, o total de linhas processadas e os itens de cada
#    veiculo em `myInventoryList`.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer `copy.deepcopy(myVehicle)`: usar apenas `currentVehicle = myVehicle`
#   ou copiar referencia compartilhada faz com que alterar um dicionario afete
#   os outros itens guardados na lista.
# - Confundir `=` com `==`: `=` guarda valor em variavel; `==` compara se
#   dois valores sao iguais (como em `if lineCount == 0:`).
# - Esquecer de incrementar `lineCount += 1`: se `lineCount` ficar sempre `0`,
#   o `if` continuara tratando linhas de dados como cabecalho.
# - Achar que `row[3]` ou `row[6]` ja sao `int` ou `float`: dados lidos pelo
#   `csv.reader` vem como `str` (texto). Para calcular com eles, e preciso
#   converter com `int(...)` ou `float(...)`.
# - Errar a indentacao: em Python, recuos errados causam `IndentationError` ou
#   mudam o que roda dentro de `if`, `else`, `for` ou `with`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Considerando `car_fleet.csv` com 1 cabecalho e 4 carros (total de 5 linhas),
# ao executar `python3 composite-dados.py`, o programa imprime os valores
# iniciais de `myVehicle`, processa as 5 linhas (`Processed 5 lines.`) e ao
# final exibe os dados de cada veiculo de `myInventoryList`, comecando por:
#
# vin : TMX20122
# -----
# make : AnyCompany Motors
# -----
# model : Coupe
# -----
# year : 2012
# -----
# range : 335
# -----
# topSpeed : 155
# -----
# zeroSixty : 4.1
# -----
# mileage : 50000
# -----
# ... (seguido pelos demais veiculos da lista)


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: reads a CSV file containing vehicle records
# (`car_fleet.csv`), loops through each row, copies the fields into a
# template dictionary (`myVehicle`) using deep copy (`copy.deepcopy`), appends
# each vehicle dictionary into a list (`myInventoryList`), and finally prints
# every vehicle's properties to the screen.
#
# Everyday analogy: picture a blank template form for each car (`myVehicle`).
# You read a row from a spreadsheet (`car_fleet.csv`), make a fresh copy of
# that form (`copy.deepcopy`), fill in the vehicle details, put the completed
# form inside a filing folder (`myInventoryList`), and at the end read out all
# filed forms.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Imports (`import`):
# - `import csv`: imports the built-in `csv` module to read and write
#   comma-separated files.
# - `import copy`: imports the built-in `copy` module to copy objects,
#   including `copy.deepcopy(...)`.
#
# --- Template dictionary and inventory list:
# - `myVehicle = { ... }`: creates a dictionary (`dict`) of `key : value`
#   pairs representing a vehicle (`"vin"`, `"make"`, `"model"`, `"year"`,
#   `"range"`, `"topSpeed"`, `"zeroSixty"`, `"mileage"`). Initial values are
#   `"<empty>"` (string), `0` (integer `int`), and `0.0` (float).
# - `for chave, value in myVehicle.items():`: iterates over each key and value
#   returned by the dictionary's `.items()` method. `chave` is the loop
#   variable name used here (matching the translated lab text).
# - `print("{} : {}".format(chave,value))`: prints each key and its initial
#   value using `.format(...)` with `{}` placeholders.
# - `myInventoryList = []`: creates an empty list (`list`) using square
#   brackets `[]` to store each vehicle dictionary read from the CSV.
#
# --- Reading the CSV and building the list (`with open`, `if / else`, `for`):
# - `with open('car_fleet.csv') as csvFile:`: `open(...)` opens
#   `car_fleet.csv` from disk, and `with ... as csvFile:` ensures the file is
#   closed automatically when the block finishes, even if an error occurs.
# - `csvReader = csv.reader(csvFile, delimiter=',')`: creates a CSV reader
#   that splits each line using a comma `,` as the delimiter.
# - `lineCount = 0`: initializes a line counter at `0` to track which line is
#   being read.
# - `for row in csvReader:`: iterates over each row (`row`, returned as a
#   list of strings) in the CSV file.
# - `if lineCount == 0:`: checks whether this is the first row (`0`, the
#   header). `if` runs the indented block below only when the condition is
#   true. `==` tests equality (unlike `=`, which assigns a value).
# - `print(f'Column names are: {", ".join(row)}')`: uses an f-string
#   (`f'...'`) to embed expressions inside `{}`. `", ".join(row)` joins the
#   column names with comma and space.
# - `lineCount += 1`: adds `1` to `lineCount` (`lineCount = lineCount + 1`).
# - `else:`: provides the branch that runs when the `if` condition is false
#   (the vehicle data rows, where `lineCount` is not `0`).
# - `print(f'vin: {row[0]} ...')`: reads each column of the current row by
#   index (`row[0]` through `row[7]`) inside an f-string.
# - `currentVehicle = copy.deepcopy(myVehicle)`: creates a deep, independent
#   copy of `myVehicle` in memory. Without `deepcopy`, entries would share the
#   same dictionary and get overwritten by the last row.
# - `currentVehicle["vin"] = row[0]` (and remaining fields through `row[7]`):
#   assigns each key on the new dictionary using the current CSV row. Note:
#   values from `csv.reader` arrive as strings (`str`), so `row[3]` is
#   `"2012"` and `row[6]` is `"4.1"` as text unless cast to `int` or `float`.
# - `myInventoryList.append(currentVehicle)`: `.append(...)` adds
#   `currentVehicle` to the end of `myInventoryList`.
# - `print(f'Processed {lineCount} lines.')`: after the `for` loop finishes
#   (at the `with` block's indentation level), prints the total lines
#   processed.
#
# --- Printing the final inventory:
# - `for myCarProperties in myInventoryList:`: outer loop taking each car
#   dictionary from `myInventoryList`.
# - `    for chave, value in myCarProperties.items():`: inner loop (more
#   indented, inside the first `for`) iterating over each key/value pair of
#   the current car.
# - `        print("{} : {}".format(chave,value))` and
#   `        print("-----")`: print each field and a separator line. Note on
#   indentation here: because `print("-----")` is indented at the same level
#   as `print("{} : {}".format(chave,value))` inside the inner loop, it runs
#   after each field rather than once per car.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: `car_fleet.csv` is read from disk via `open(...)`, and the
#    `csv` and `copy` modules enter via `import`.
# 2) What changes along the way: `csv.reader` turns each CSV row into a list
#    of strings (`row`). Row `0` prints the header; data rows get a fresh
#    `copy.deepcopy(myVehicle)` dictionary, fill keys from `row[0..7]`, and
#    are appended to `myInventoryList` via `.append(...)`. Finally, nested
#    `for` loops read each dictionary from the list and each key/value pair
#    from the dictionary.
# 3) What comes out as result: formatted lines are sent to standard output
#    (terminal) showing the initial `myVehicle` pairs, the CSV column names,
#    each row, total lines processed (`Processed 5 lines.`), and each car's
#    fields from `myInventoryList`.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting `copy.deepcopy(myVehicle)`: sharing the same dictionary object
#   causes later rows to overwrite earlier entries in the list.
# - Confusing `=` with `==`: `=` assigns a value to a variable; `==` checks
#   whether two values are equal (as in `if lineCount == 0:`).
# - Forgetting `lineCount += 1`: if `lineCount` stays `0`, the `if` branch
#   keeps treating data rows as header rows.
# - Assuming `row[3]` or `row[6]` are already `int` or `float`: `csv.reader`
#   returns strings (`str`); wrap with `int(...)` or `float(...)` when doing
#   numeric math.
# - Indentation mistakes: wrong leading spaces cause `IndentationError` or
#   change which lines belong to `if`, `else`, `for`, or `with`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# With `car_fleet.csv` having 1 header row and 4 vehicle rows (5 lines
# total), running `python3 composite-dados.py` prints the initial `myVehicle`
# items, processes all 5 lines (`Processed 5 lines.`), and then outputs the
# fields of each vehicle in `myInventoryList`, starting with:
#
# vin : TMX20122
# -----
# make : AnyCompany Motors
# -----
# model : Coupe
# -----
# year : 2012
# -----
# range : 335
# -----
# topSpeed : 155
# -----
# zeroSixty : 4.1
# -----
# mileage : 50000
# -----
# ... (followed by the remaining vehicles in the list)

import csv
import copy

myVehicle = {
    "vin" : "<empty>",
    "make" : "<empty>" ,
    "model" : "<empty>" ,
    "year" : 0,
    "range" : 0,
    "topSpeed" : 0,
    "zeroSixty" : 0.0,
    "mileage" : 0
}

for chave, value in myVehicle.items():
    print("{} : {}".format(chave,value))

myInventoryList = []

with open('car_fleet.csv') as csvFile:
    csvReader = csv.reader(csvFile, delimiter=',')  
    lineCount = 0  
    for row in csvReader:
        if lineCount == 0:
            print(f'Column names are: {", ".join(row)}')  
            lineCount += 1  
        else:  
            print(f'vin: {row[0]} make: {row[1]}, model: {row[2]}, year: {row[3]}, range: {row[4]}, topSpeed: {row[5]}, zeroSixty: {row[6]}, mileage: {row[7]}')  
            currentVehicle = copy.deepcopy(myVehicle)  
            currentVehicle["vin"] = row[0]  
            currentVehicle["make"] = row[1]  
            currentVehicle["model"] = row[2]  
            currentVehicle["year"] = row[3]  
            currentVehicle["range"] = row[4]  
            currentVehicle["topSpeed"] = row[5]  
            currentVehicle["zeroSixty"] = row[6]  
            currentVehicle["mileage"] = row[7]  
            myInventoryList.append(currentVehicle)  
            lineCount += 1  
    print(f'Processed {lineCount} lines.')

for myCarProperties in myInventoryList:
    for chave, value in myCarProperties.items():
        print("{} : {}".format(chave,value))
        print("-----")