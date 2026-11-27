# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: le o arquivo `preproinsulin-seq.txt` com a sequencia
# bruta da pre-proinsulina humana, remove cabecalho (`ORIGIN`), numeros de
# linha, `//`, espacos e quebras de linha usando expressoes regulares (`re`),
# valida que a sequencia limpa tem 110 caracteres e grava os arquivos
# `preproinsulin-seq-clean.txt`, `lsinsulin-seq-clean.txt` (1-24),
# `binsulin-seq-clean.txt` (25-54), `cinsulin-seq-clean.txt` (55-89) e
# `ainsulin-seq-clean.txt` (90-110) conferindo o tamanho de cada um.
#
# Analogia do dia a dia: e como pegar uma tira de texto anotada num papel
# sujo com numeros de linha e bordas, limpar tudo o que nao e letra da
# sequencia, conferir o comprimento total e recortar pedacos exatos em
# etiquetas separadas para cada parte da insulina.


# ==============================================================================
# 2. LINHA POR LINHA / BLOCO POR BLOCO (PT-BR)
# ==============================================================================
# `#`: inicia um comentario. Tudo que vem depois de `#` na mesma linha e
# ignorado pelo Python na hora de rodar e serve apenas para leitura humana.
#
# --- Importacao e configuracao de caminhos:
# - `import re`: importa o modulo padrao `re` para trabalhar com expressoes
#   regulares (padroes de busca e substituicao em texto).
# - `from pathlib import Path`: importa `Path` do modulo padrao `pathlib` para
#   manipular caminhos de arquivos no disco de forma limpa.
# - `base_dir = Path(__file__).resolve().parent`: `__file__` guarda o caminho
#   do script atual; `.resolve().parent` obtem a pasta onde o script esta
#   salvo, para ler e salvar os arquivos na mesma pasta do script.
# - `raw_path = base_dir / "preproinsulin-seq.txt"`: o operador `/` em
#   objetos `Path` junta pastas e nomes de arquivos.
#
# --- Leitura e limpeza com regex (`re.sub`):
# - `raw_text = raw_path.read_text(encoding="utf-8")`: le todo o conteudo do
#   arquivo de entrada como string (`str`) usando codificacao UTF-8.
# - `clean_seq = re.sub(r"(?m)^\s*ORIGIN\b|\b\d+\b|//|\s+", "", raw_text)`:
#   `re.sub(padrao, substituicao, texto)` procura trechos que casam com o
#   padrao e os troca por `""` (vazio, removendo-os).
#   * `r"..."`: raw string (string bruta), evita que barras `\` sejam
#     interpretadas antes pelo Python.
#   * `(?m)`: ativa o modo multilinha (`^` e `$` passam a valer para cada
#     linha).
#   * `^\s*ORIGIN\b`: remove a palavra `ORIGIN` no inicio de linha (mesmo
#     com espacos antes).
#   * `\b\d+\b`: remove numeros inteiros isolados (como `1` e `61`).
#   * `//`: remove as duas barras finais.
#   * `\s+`: remove espacos, tabulacoes, `\n` e `\r`.
# - `clean_seq = clean_seq.lower()`: garante letras minusculas usando o
#   metodo `.lower()` de string.
# - `if len(clean_seq) != 110:`: `if` testa uma condicao; `len(...)`
#   retorna a quantidade de caracteres de `clean_seq`; `!=` significa
#   "diferente de". Se nao tiver 110 caracteres, dispara um erro.
# - `    raise ValueError(...)`: linha indentada (4 espacos) dentro do `if`
#   que interrompe o programa com `ValueError` caso o tamanho esperado falhe.
#
# --- Fatiamento (slicing) e gravacao dos arquivos:
# - `segments = { ... }`: cria um dicionario (`dict`) mapeando o nome de cada
#   arquivo de saida para uma fatia da string `clean_seq` usando colchetes
#   `[inicio:fim]`. Em Python, o indice comeca em `0` e o indice final do
#   fatiamento e exclusivo (nao entra no corte):
#   * `clean_seq[0:24]`: pega posicoes `0` a `23` -> 24 caracteres (aminoacidos
#     1-24).
#   * `clean_seq[24:54]`: pega posicoes `24` a `53` -> 30 caracteres (aminoacidos
#     25-54).
#   * `clean_seq[54:89]`: pega posicoes `54` a `88` -> 35 caracteres (aminoacidos
#     55-89).
#   * `clean_seq[89:110]`: pega posicoes `89` a `109` -> 21 caracteres
#     (aminoacidos 90-110).
# - `(base_dir / "preproinsulin-seq-clean.txt").write_text(clean_seq)`: grava a
#   sequencia limpa de 110 caracteres no arquivo de saida.
# - `for filename, segment in segments.items():`: `for ... in` percorre cada
#   par chave e valor retornado por `.items()`.
# - `    out_path = base_dir / filename`: indentado com 4 espacos dentro do
#   `for`, monta o caminho do arquivo de saida.
# - `    out_path.write_text(segment)`: grava o trecho correspondente no
#   arquivo.
# - `    print(f"{filename}: {len(segment)} chars -> {segment}")`: f-string
#   (`f"..."`) que exibe o nome do arquivo, a quantidade de caracteres e o
#   conteudo salvo.
#
# --- Termos da estrutura que nao aparecem neste codigo:
# - `def`: palavra-chave usada para criar (definir) uma funcao nova.
# - `return`: palavra-chave usada dentro de uma funcao para devolver um valor a
#   quem a chamou.
# - `else`: bloco alternativo quando a condicao de um `if` e falsa (aqui ha
#   apenas `if` sem `else`).


# ==============================================================================
# 3. COMO OS DADOS SE MOVEM (PT-BR)
# ==============================================================================
# 1) O que entra: o texto bruto de `preproinsulin-seq.txt` entra na memoria
#    via `.read_text(...)`.
# 2) O que muda no meio do caminho: `re.sub(...)` retira `ORIGIN`, numeros,
#    `//`, espacos e quebras de linha, `.lower()` padroniza em minusculas,
#    `len(clean_seq)` e validado em `110`, e `clean_seq` e fatiada em quatro
#    trechos (`[0:24]`, `[24:54]`, `[54:89]`, `[89:110]`).
# 3) O que sai como resultado: cinco arquivos `.txt` sao gravados no disco e
#    uma linha com contagem e sequencia de cada segmento e impressa no
#    terminal via `print(...)`.


# ==============================================================================
# 4. PEGADINHAS COMUNS (PT-BR)
# ==============================================================================
# - Esquecer que o limite final do fatiamento `[inicio:fim]` e exclusivo:
#   `clean_seq[0:24]` retorna 24 caracteres (indices `0` ate `23`). Usar
#   `[0:25]` pegaria 25 caracteres.
# - Esquecer `r""` em expressoes regulares: sem `r` antes das aspas, sequencias
#   com barra podem ser interpretadas pelo Python antes de chegar ao `re`.
# - Remover digitos que facam parte de algum nome de arquivo ou cabecalho
#   inesperado: `\b\d+\b` remove numeros isolados como `1` e `61`, mas em
#   arquivos reais do NCBI e bom conferir sempre `len(clean_seq) == 110`.
# - Errar a indentacao: linhas dentro do `if` ou do `for` precisam manter o
#   mesmo recuo (4 espacos).
# - Rodar sem o arquivo `preproinsulin-seq.txt` na pasta: sem o arquivo de
#   origem, `.read_text(...)` gera `FileNotFoundError`.


# ==============================================================================
# 5. EXEMPLO PRATICO (PT-BR)
# ==============================================================================
# Com `preproinsulin-seq.txt` contendo a sequencia da pre-proinsulina humana
# (110 aminoacidos), ao rodar `python3 analyze-insulin.py`, o terminal exibe:
#
# preproinsulin-seq-clean.txt: 110 chars -> malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqpl alegslqkrgiveqcctsicslyqlenycn (sem espaco)
# lsinsulin-seq-clean.txt: 24 chars -> malwmrllpllallalwgpdpaaa
# binsulin-seq-clean.txt: 30 chars -> fvnqhlcgshlvealylvcgergffytpkt
# cinsulin-seq-clean.txt: 35 chars -> rreaedlqvgqvelgggpgagslqplalegslqkr
# ainsulin-seq-clean.txt: 21 chars -> giveqcctsicslyqlenycn


# ==============================================================================
# 1. GENERAL SUMMARY (EN)
# ==============================================================================
# What this code does: reads `preproinsulin-seq.txt` containing the raw
# human preproinsulin sequence, removes the header (`ORIGIN`), line numbers,
# `//`, spaces, and line breaks using regular expressions (`re`), checks that
# the cleaned sequence has 110 characters, and writes
# `preproinsulin-seq-clean.txt`, `lsinsulin-seq-clean.txt` (1-24),
# `binsulin-seq-clean.txt` (25-54), `cinsulin-seq-clean.txt` (55-89), and
# `ainsulin-seq-clean.txt` (90-110) while printing each length.
#
# Everyday analogy: it is like taking a raw strip of text with line numbers
# and borders, stripping out everything that is not part of the sequence,
# checking the total length, and cutting exact pieces onto separate labels
# for each insulin segment.


# ==============================================================================
# 2. LINE BY LINE / BLOCK BY BLOCK (EN)
# ==============================================================================
# `#`: starts a comment. Everything after `#` on the same line is ignored by
# Python at runtime and exists only for human notes.
#
# --- Imports and path setup:
# - `import re`: imports the built-in `re` module for regular expression
#   pattern matching and replacement.
# - `from pathlib import Path`: imports `Path` from the built-in `pathlib`
#   module to handle file paths cleanly.
# - `base_dir = Path(__file__).resolve().parent`: `__file__` holds the current
#   script path; `.resolve().parent` gets the folder containing the script so
#   files are read and written in that same folder.
# - `raw_path = base_dir / "preproinsulin-seq.txt"`: the `/` operator on a
#   `Path` object joins folder paths and filenames.
#
# --- Reading and cleaning with regex (`re.sub`):
# - `raw_text = raw_path.read_text(encoding="utf-8")`: reads the full input
#   file as a string (`str`) using UTF-8 encoding.
# - `clean_seq = re.sub(r"(?m)^\s*ORIGIN\b|\b\d+\b|//|\s+", "", raw_text)`:
#   `re.sub(pattern, replacement, text)` replaces matches with `""` (empty
#   string, deleting them).
#   * `r"..."`: raw string literal so backslashes are passed directly to the
#     regex engine.
#   * `(?m)`: enables multiline mode so `^` and `$` match each line.
#   * `^\s*ORIGIN\b`: matches `ORIGIN` at the start of a line (with optional
#     leading spaces).
#   * `\b\d+\b`: matches standalone numbers such as `1` and `61`.
#   * `//`: matches the double slashes.
#   * `\s+`: matches spaces, tabs, newlines (`\n`), and carriage returns
#     (`\r`).
# - `clean_seq = clean_seq.lower()`: converts letters to lowercase using the
#   string `.lower()` method.
# - `if len(clean_seq) != 110:`: `if` tests a condition; `len(...)` returns
#   the character count of `clean_seq`; `!=` means "not equal to". Raises an
#   error if the length is not 110.
# - `    raise ValueError(...)`: indented 4 spaces inside `if`, raising a
#   `ValueError` if the expected length check fails.
#
# --- Slicing and writing output files:
# - `segments = { ... }`: creates a dictionary (`dict`) mapping each output
#   filename to a slice of `clean_seq` using square brackets `[start:stop]`.
#   Python indexing starts at `0`, and the stop index is exclusive:
#   * `clean_seq[0:24]`: indices `0` through `23` -> 24 characters (amino
#     acids 1-24).
#   * `clean_seq[24:54]`: indices `24` through `53` -> 30 characters (amino
#     acids 25-54).
#   * `clean_seq[54:89]`: indices `54` through `88` -> 35 characters (amino
#     acids 55-89).
#   * `clean_seq[89:110]`: indices `89` through `109` -> 21 characters (amino
#     acids 90-110).
# - `(base_dir / "preproinsulin-seq-clean.txt").write_text(clean_seq)`: writes
#   the 110-character cleaned sequence to disk.
# - `for filename, segment in segments.items():`: `for ... in` iterates over
#   each key/value pair returned by `.items()`.
# - `    out_path = base_dir / filename`: indented 4 spaces inside `for`,
#   builds the output path.
# - `    out_path.write_text(segment)`: writes the slice to its target file.
# - `    print(f"{filename}: {len(segment)} chars -> {segment}")`: f-string
#   (`f"..."`) printing the filename, character count, and saved sequence.
#
# --- Terms from your structure not used in this code:
# - `def`: keyword used to define a new function.
# - `return`: keyword used inside a function to send back a value to the
#   caller.
# - `else`: fallback branch when an `if` condition is false (only `if` is
#   used here, with no `else`).


# ==============================================================================
# 3. HOW DATA MOVES (EN)
# ==============================================================================
# 1) What enters: raw text from `preproinsulin-seq.txt` enters memory via
#    `.read_text(...)`.
# 2) What changes along the way: `re.sub(...)` strips `ORIGIN`, numbers,
#    `//`, spaces, and line breaks; `.lower()` normalizes casing;
#    `len(clean_seq)` is checked against `110`; and `clean_seq` is sliced
#    into four segments (`[0:24]`, `[24:54]`, `[54:89]`, `[89:110]`).
# 3) What comes out as result: five `.txt` files are written to disk and each
#    segment's character count and sequence are printed to standard output
#    (terminal) via `print(...)`.


# ==============================================================================
# 4. COMMON PITFALLS (EN)
# ==============================================================================
# - Forgetting that the stop index in `[start:stop]` is exclusive:
#   `clean_seq[0:24]` takes 24 characters (indices `0` to `23`). Using `[0:25]`
#   would take 25 characters.
# - Forgetting `r""` on regex strings: without a raw string prefix, escape
#   sequences can be handled by Python before reaching `re`.
# - Removing unexpected digits: `\b\d+\b` removes standalone numbers like `1`
#   and `61`, so always verify `len(clean_seq) == 110` on actual inputs.
# - Indentation errors: lines inside `if` or `for` must keep consistent
#   indentation (4 spaces).
# - Missing `preproinsulin-seq.txt`: if the input file is not in the folder,
#   `.read_text(...)` raises `FileNotFoundError`.


# ==============================================================================
# 5. PRACTICAL EXAMPLE (EN)
# ==============================================================================
# With `preproinsulin-seq.txt` holding the 110-amino-acid human
# preproinsulin sequence, running `python3 analyze-insulin.py` prints:
#
# preproinsulin-seq-clean.txt: 110 chars -> malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqpl alegslqkrgiveqcctsicslyqlenycn (continuous string)
# lsinsulin-seq-clean.txt: 24 chars -> malwmrllpllallalwgpdpaaa
# binsulin-seq-clean.txt: 30 chars -> fvnqhlcgshlvealylvcgergffytpkt
# cinsulin-seq-clean.txt: 35 chars -> rreaedlqvgqvelgggpgagslqplalegslqkr
# ainsulin-seq-clean.txt: 21 chars -> giveqcctsicslyqlenycn

import re
from pathlib import Path

base_dir = Path(__file__).resolve().parent
raw_path = base_dir / "preproinsulin-seq.txt"

raw_text = raw_path.read_text(encoding="utf-8")
clean_seq = re.sub(r"(?m)^\s*ORIGIN\b|\b\d+\b|//|\s+", "", raw_text).lower()

if len(clean_seq) != 110:
    raise ValueError(f"Expected 110 characters, got {len(clean_seq)}")

(base_dir / "preproinsulin-seq-clean.txt").write_text(clean_seq, encoding="utf-8")
print(f"preproinsulin-seq-clean.txt: {len(clean_seq)} chars -> {clean_seq}")

segments = {
    "lsinsulin-seq-clean.txt": clean_seq[0:24],
    "binsulin-seq-clean.txt": clean_seq[24:54],
    "cinsulin-seq-clean.txt": clean_seq[54:89],
    "ainsulin-seq-clean.txt": clean_seq[89:110],
}

for filename, segment in segments.items():
    out_path = base_dir / filename
    out_path.write_text(segment, encoding="utf-8")
    print(f"{filename}: {len(segment)} chars -> {segment}")