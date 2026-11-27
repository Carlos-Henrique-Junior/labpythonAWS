# labpythonAWS

Laboratórios do curso **Introduction to Programming** da AWS, feitos em Python 3.
Cada pasta é um laboratório independente, com o código que eu escrevi e — onde faz
sentido — os dados de entrada.

O material original é um roteiro em PDF/HTML dentro do ambiente de laboratório da
AWS (VS Code no EC2, diretório `/home/ec2-user/environment`). Aqui está o que
sobrou de útil dele: o código, rodando, e a explicação do que cada exercício
ensina.

## Como rodar

Só precisa de Python 3. Nenhuma dependência externa — os dois laboratórios de
insulina usam apenas `re` e o de inventário usa `csv` e `copy`, todos da
biblioteca padrão.

```bash
git clone https://github.com/Carlos-Henrique-Junior/labpythonAWS.git
cd labpythonAWS
python3 labs/01-hello-world/hello-world.py
```

Dois laboratórios pedem entrada do teclado. Para rodar sem digitar:

```bash
printf 'Maria\nblue\ndog\n' | python3 labs/03-strings/strings.py
printf 'yes\nstamps\n'      | python3 labs/07-conditionals/conditionals.py
printf '1\n2\n3\n4\n5\n'    | python3 labs/08-loops/loops.py
```

## Os laboratórios

| # | Pasta | O que ensina |
|---|---|---|
| 01 | `hello-world` | Primeiro programa: `print`, extensão `.py`, executar com `python3 arquivo.py` |
| 02 | `numeric-types` | `int`, `float`, `complex` e `bool`; `type()` e conversão com `str()` |
| 03 | `strings` | Tipo `str`, concatenação com `+`, `input()` e formatação com `format()` |
| 04 | `collections` | `list` (mutável), `tuple` (imutável) e `dict` (chave nomeada) |
| 05 | `categorize-values` | Lista com tipos misturados e `for` para descobrir o tipo de cada item |
| 06 | `composite-data` | Dicionário dentro de lista, leitura de CSV e por que `copy.deepcopy` é obrigatório |
| 07 | `conditionals` | `if`, `else`, `elif` e o efeito de só um caminho executar |
| 08 | `loops` | `while` (adivinhar número) e `for` com `range()` |
| 09 | `git-github` | Criar repositório no GitHub, subir arquivos, baixar em zip (sem código) |
| 10 | `insulin-prep` | Limpar a sequência da pré-proinsulina com regex e separar as cadeias |
| 11 | `insulin-strings` | Sequência como string e cálculo do peso molecular |

## O que cada laboratório de insulina faz

A **pré-proinsulina humana** tem 110 aminoácidos. O arquivo baixado do NCBI vem
sujo: cabeçalho `ORIGIN`, numeração de linha, espaços e o marcador `//`.

O laboratório 10 limpa esse texto com regex, confere que sobraram **110
aminoácidos** e grava as quatro cadeias em arquivos separados:

| Arquivo | Aminoácidos | Tamanho | O que é |
|---|---|---|---|
| `lsinsulin-seq-clean.txt` | 1–24 | 24 | sequência sinal |
| `binsulin-seq-clean.txt` | 25–54 | 30 | cadeia B |
| `cinsulin-seq-clean.txt` | 55–89 | 35 | peptídeo C |
| `ainsulin-seq-clean.txt` | 90–110 | 21 | cadeia A |

A insulina madura é **cadeia B + cadeia A** (51 aminoácidos): a sequência sinal e
o peptídeo C são cortados no processamento.

O laboratório 11 soma o peso de cada aminoácido e chega a **5.796 Da**, perto do
valor clássico de **5.808 Da**. A diferença de 12 Da vem de dois detalhes que o
roteiro original não explica:

1. Cada ligação peptídica perde uma molécula de água (18,015 Da) — por isso o
   cálculo subtrai `18,015 × (n − 1)`.
2. Os pesos usados são médias dos aminoácidos livres; o valor de tabela usa massa
   de resíduo. Com massas exatas de resíduo, fecha nos 5.808.

## Três coisas que o roteiro ensina e que valem escrever

**`range(0, 11)` imprime até 10.** O limite superior não é incluído. Errar isso é
o clássico "por que meu loop rodou uma vez a menos".

**Sem `copy.deepcopy`, a lista guarda o mesmo dicionário várias vezes.** O Python
copia a *referência*, não o conteúdo: você preenche quatro carros e todos apontam
para o último. O laboratório 06 é sobre isso.

**`bool` é um `int` disfarçado.** `True` é 1 e `False` é 0, e `type()` mostra
`<class 'bool'>` só por conveniência.

## Estrutura

```
labs/
├── 01-hello-world/
├── 02-numeric-types/
├── 03-strings/
├── 04-collections/
├── 05-categorize-values/
├── 06-composite-data/      # + car_fleet.csv
├── 07-conditionals/
├── 08-loops/
├── 09-git-github/          # só documentação
├── 10-insulin-prep/        # + preproinsulin-seq.txt e as 4 cadeias limpas
└── 11-insulin-strings/
```

## Nota sobre a tradução do material

O roteiro original foi traduzido de forma automática e trazia `verdadeiro` e
`falso` no lugar de `True` e `False`, e "dados type" no lugar de "data type".
O código aqui usa a sintaxe correta de Python; nada de `verdadeiro` como
identificador.

## Ambiente original

Os laboratórios rodavam no **AWS Learner Lab**: uma instância EC2 com VS Code
Server (`LabIDEURL` e `LabIDEPassword`), sem persistência entre sessões — ao
encerrar, a instância é destruída. Por isso o código vive aqui, versionado.

---

Curso: *Introduction to Programming* — AWS Training and Certification.
Código: Carlos Henrique Costa da Silva Junior.
