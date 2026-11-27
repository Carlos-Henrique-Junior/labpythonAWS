# labpythonAWS

Projeto completo do curso **Introduction to Programming** da AWS, em Python 3.
Todos os laboratórios estão aqui, organizados por módulo, cada um com o código que
foi escrito no laboratório e o comentário explicando o que ele faz.

O material original roda em um laboratório da AWS — instância EC2 com VS Code
Server, acesso por `LabIDEURL` e `LabIDEPassword`, e **sem persistência**: ao
encerrar, a máquina é destruída. Por isso o código vive aqui, versionado.

English version: [README.en.md](README.en.md)

## Como rodar

Cada laboratório é independente e usa só a biblioteca padrão. Entre na pasta e
execute:

```bash
cd modulo-1-fundamentos/01-hello-world
python3 lab-108-hello-world.py
```

Quatro laboratórios pedem entrada pelo teclado. Para rodar sem digitar:

```bash
cd modulo-1-fundamentos/03-strings
printf 'Maria\nblue\ndog\n' | python3 lab-110-strings.py

cd modulo-1-fundamentos/07-condicionais
printf 'yes\nstamps\n' | python3 lab-114-condicionais.py

cd modulo-1-fundamentos/08-loops
printf '1\n2\n3\n4\n5\n' | python3 lab-115-loops.py

cd modulo-3-funcoes-arquivos-sistema/13-cifra-de-cesar
printf 'new message\n4\n' | python3 lab-124-cifra-de-cesar.py
```

## Estrutura

```
labpythonAWS/
├── README.md          ← este arquivo (PT-BR)
├── README.en.md       ← English version
│
├── modulo-1-fundamentos/
│   ├── 01-hello-world/lab-108-hello-world.py
│   ├── 02-tipos-numericos/lab-109-tipos-numericos.py
│   ├── 03-strings/lab-110-strings.py
│   ├── 04-colecoes/lab-111-colecoes.py
│   ├── 05-categorizar-valores/lab-112-categorizar-valores.py
│   ├── 06-tipos-compostos/          (lab-113 + car_fleet.csv)
│   ├── 07-condicionais/lab-114-condicionais.py
│   ├── 08-loops/lab-115-loops.py
│   └── 09-git-github/README.md      (laboratório sem código)
│
├── modulo-2-insulina/
│   ├── 10-preparar-sequencia/       (lab-118 + preproinsulin-seq.txt + as 4 cadeias)
│   ├── 11-peso-molecular/lab-120-peso-molecular.py
│   └── 12-carga-liquida/lab-122-carga-liquida.py
│
├── modulo-3-funcoes-arquivos-sistema/
│   ├── 13-cifra-de-cesar/lab-124-cifra-de-cesar.py
│   ├── 14-manipulador-json/         (lab-126 + jsonFileHandler.py + calc_weight_json.py + files/insulin.json)
│   ├── 15-administracao-de-sistema/lab-128-administracao-de-sistema.py
│   └── 16-depurador/lab-129-depurador.py
│
└── modulo-4-depuracao/
    └── 17-depuracao-cifra-de-cesar/lab-130-depuracao-cifra-de-cesar.py
```

**Convenção de nome:** `lab-NNN-descricao.py`. O número é a ordem do laboratório na
plataforma da AWS — permite rastrear o original — e o sufixo diz o que o arquivo
faz. Cada arquivo traz, no topo, resumo em português, analogia e o equivalente em
inglês.

## Módulo 1 — Fundamentos

| # | Arquivo | O que ensina |
|---|---|---|
| 108 | `hello-world` | `print`, extensão `.py`, executar com `python3 arquivo.py` |
| 109 | `tipos-numericos` | `int`, `float`, `complex`, `bool`; `type()` e `str()` |
| 110 | `strings` | Concatenação com `+`, `input()` e formatação com `format()` |
| 111 | `colecoes` | `list` mutável, `tuple` imutável e `dict` com chave nomeada |
| 112 | `categorizar-valores` | Lista com tipos misturados e `for` mostrando o tipo de cada item |
| 113 | `tipos-compostos` | Dicionário dentro de lista, leitura de CSV e `copy.deepcopy` |
| 114 | `condicionais` | `if` / `else` / `elif`; só um caminho executa |
| 115 | `loops` | `while` (adivinhar número) e `for` com `range(0, 11)` |
| 09 | `git-github` | Repositório, commit, remote — a história deste repositório |

**A lição do `deepcopy`:** sem ele, todas as entradas da lista apontam para o mesmo
dicionário e o inventário termina com o último carro repetido quatro vezes — o
Python copia a referência, não o conteúdo.

**A lição do `range`:** `range(0, 11)` imprime de 0 a **10**; o limite superior não
entra. É o erro de um a menos mais comum.

## Módulo 2 — Insulina humana

A **pré-proinsulina humana** tem 110 aminoácidos. O arquivo do NCBI vem sujo:
cabeçalho `ORIGIN`, numeração de linha, espaços e `//` no fim.

| # | Arquivo | O que faz |
|---|---|---|
| 118 | `preparar-sequencia` | Limpa com regex, valida 110 caracteres e grava as 4 cadeias |
| 120 | `peso-molecular` | Conta aminoácidos, soma os pesos e compara com 5.807,63 Da |
| 122 | `carga-liquida` | Carga da insulina de pH 0 a 14, com `pKR` e `while` |

Cadeias separadas pelo laboratório 118:

| Arquivo | Aminoácidos | Tamanho | O que é |
|---|---|---|---|
| `lsinsulin-seq-clean.txt` | 1–24 | 24 | sequência sinal |
| `binsulin-seq-clean.txt` | 25–54 | 30 | cadeia B |
| `cinsulin-seq-clean.txt` | 55–89 | 35 | peptídeo C |
| `ainsulin-seq-clean.txt` | 90–110 | 21 | cadeia A |

A insulina madura é **cadeia B + cadeia A** = 51 aminoácidos; a sequência sinal e o
peptídeo C são cortados no processamento.

**Sobre o peso molecular:** o cálculo direto dá **6.696,42 Da** contra os
**5.807,63 Da** reais — erro de **15,30%**. O roteiro atribui a diferença ao
processamento pós-traducional, mas a maior parte vem de outro lugar: cada ligação
peptídica perde uma molécula de água (18,015 Da). Descontando `18,015 × (n − 1)`,
o valor cai para **~5.796 Da** — praticamente o gabarito.

## Módulo 3 — Funções, arquivos e sistema

| # | Arquivo | O que faz |
|---|---|---|
| 124 | `cifra-de-cesar` | Cifra e decifra com funções; alfabeto duplicado, chave 1–25 |
| 126 | `manipulador-json` | Módulo lê `files/insulin.json`, calcula o peso e o erro percentual |
| 128 | `administracao-de-sistema` | `os.system()` e `subprocess.run()` executando Bash |
| 129 | `depurador` | Script curto para praticar breakpoint, WATCH e step over |

Duas lições de arquitetura na cifra: **reutilizar** `encryptMessage` para decifrar
passando a chave negativa, em vez de reescrever a lógica; e **função não roda
sozinha** — sem chamar `runCaesarCipherProgram()` no fim, nada acontece.

Em administração de sistemas, a diferença que importa: `os.system()` recebe string,
`subprocess.run()` recebe lista de argumentos — e é o recomendado, porque evita
interpretação de shell.

## Módulo 4 — Depuração

Quatro versões da cifra, cada uma com um bug. As quatro corrigidas estão em
`lab-130`, e cada uma ensina uma classe de erro:

| Bug | Sintoma | Causa | Correção |
|---|---|---|---|
| 1 | `TypeError: unsupported operand type(s) for +` | soma `int` com `str`: a chave vem de `input()` como texto | `int(cipherKey)` |
| 2 | mensagem parcialmente cifrada | falta `message.upper()`; minúsculas passam intactas | aplicar `upper()` antes do loop |
| 3 | descriptografia devolve texto trocado | calcula `decryptKey` negativo e chama `encryptMessage` com `cipherKey` | passar `decryptKey` |
| 4 | saída mostra o texto cifrado | `print` exibe `myEncryptedMessage` sob o rótulo de decifrado | imprimir `myDecryptedMessage` |

O bug 1 estoura e aparece na hora; o 2 e o 4 entregam resultado errado em silêncio —
o tipo mais perigoso.

## Correções em relação ao material original

O roteiro foi traduzido automaticamente e trazia três problemas:

1. **`verdadeiro` e `falso`** apareciam como se fossem código Python. A sintaxe
   correta é `True` e `False`.
2. **"Carga"** aparecia onde deveria ser `load` (`json.Carga` em vez de
   `json.load`), e "arquivo" onde deveria ser `file`.
3. **O erro de 15,30% no peso molecular** é apresentado como limitação do programa,
   mas o motivo principal é a água perdida em cada ligação peptídica.

## Notas de organização

- `lab-124.py` era **duplicata exata** de `lab-122.py` (mesmo md5) e foi removida.
- Faltavam arquivos que os laboratórios citam: `jsonFileHandler.py`,
  `calc_weight_json.py`, `files/insulin.json` e o README do laboratório 09. Foram
  criados seguindo o padrão dos demais — resumo em português, analogia e equivalente
  em inglês no topo.
- Os arquivos vieram do laboratório em uma pasta `documents/` com nomes `lab-NNN.py`
  e foram reorganizados por módulo, mantendo o número original no nome.

---

Curso: *Introduction to Programming* — AWS Training and Certification.
