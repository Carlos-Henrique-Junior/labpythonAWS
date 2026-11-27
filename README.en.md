# labpythonAWS

Complete project from the AWS **Introduction to Programming** course, written in
Python 3. Every lab is here, organised by module, with the code written inside the
AWS lab environment and the comments explaining what it does.

The original material runs inside an AWS lab — an EC2 instance with VS Code Server,
reached through `LabIDEURL` and `LabIDEPassword`, with **no persistence**: once you
end the lab, the machine is destroyed. That is why the code lives here, under
version control.

Versão em português: [README.md](README.md)

## How to run

Every lab is standalone and uses only the Python standard library. Change into the
lab folder and run the file:

```bash
cd modulo-1-fundamentos/01-hello-world
python3 lab-108-hello-world.py
```

Four labs ask for keyboard input. To run them non-interactively:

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

## Layout

```
labpythonAWS/
├── README.md          ← Portuguese version
├── README.en.md       ← this file (English)
│
├── modulo-1-fundamentos/                     (module 1 — fundamentals)
│   ├── 01-hello-world/lab-108-hello-world.py
│   ├── 02-tipos-numericos/lab-109-tipos-numericos.py
│   ├── 03-strings/lab-110-strings.py
│   ├── 04-colecoes/lab-111-colecoes.py
│   ├── 05-categorizar-valores/lab-112-categorizar-valores.py
│   ├── 06-tipos-compostos/                   (lab-113 + car_fleet.csv)
│   ├── 07-condicionais/lab-114-condicionais.py
│   ├── 08-loops/lab-115-loops.py
│   └── 09-git-github/README.md               (no code in this lab)
│
├── modulo-2-insulina/                        (module 2 — human insulin)
│   ├── 10-preparar-sequencia/                (lab-118 + sequence files)
│   ├── 11-peso-molecular/lab-120-peso-molecular.py
│   └── 12-carga-liquida/lab-122-carga-liquida.py
│
├── modulo-3-funcoes-arquivos-sistema/        (module 3 — functions, files, system)
│   ├── 13-cifra-de-cesar/lab-124-cifra-de-cesar.py
│   ├── 14-manipulador-json/                  (lab-126 + module + data)
│   ├── 15-administracao-de-sistema/lab-128-administracao-de-sistema.py
│   └── 16-depurador/lab-129-depurador.py
│
└── modulo-4-depuracao/                       (module 4 — debugging)
    └── 17-depuracao-cifra-de-cesar/lab-130-depuracao-cifra-de-cesar.py
```

**Naming convention:** `lab-NNN-description.py`. The number is the lab's position on
the AWS platform, which keeps the file traceable back to the original; the suffix
says what the file does. Folder names are in Portuguese to match the rest of the
project.

## Module 1 — Fundamentals

| # | File | What it teaches |
|---|---|---|
| 108 | `hello-world` | `print`, the `.py` extension, running with `python3 file.py` |
| 109 | `tipos-numericos` | `int`, `float`, `complex`, `bool`; `type()` and `str()` |
| 110 | `strings` | Concatenation with `+`, `input()` and `format()` |
| 111 | `colecoes` | mutable `list`, immutable `tuple`, key-addressed `dict` |
| 112 | `categorizar-valores` | A list holding mixed types, with `for` reporting each type |
| 113 | `tipos-compostos` | Dictionary inside a list, CSV reading and `copy.deepcopy` |
| 114 | `condicionais` | `if` / `else` / `elif`; only one branch runs |
| 115 | `loops` | `while` (guess the number) and `for` with `range(0, 11)` |
| 09 | `git-github` | Repository, commit, remote — the story of this repo |

**The `deepcopy` lesson:** without it every list entry points at the same
dictionary, and the inventory ends up with the last car repeated four times.
Python copies the reference, not the content.

**The `range` lesson:** `range(0, 11)` prints 0 through **10**. The upper bound is
excluded — the classic off-by-one.

## Module 2 — Human insulin

Human **preproinsulin** has 110 amino acids. The file downloaded from NCBI is dirty:
an `ORIGIN` header, line numbers, spaces and a trailing `//`.

| # | File | What it does |
|---|---|---|
| 118 | `preparar-sequencia` | Regex cleaning, validates 110 characters, saves the 4 chains |
| 120 | `peso-molecular` | Counts amino acids, sums the weights, compares with 5,807.63 Da |
| 122 | `carga-liquida` | Net charge of insulin from pH 0 to 14, using `pKR` and `while` |

Chains produced by lab 118:

| File | Amino acids | Length | What it is |
|---|---|---|---|
| `lsinsulin-seq-clean.txt` | 1–24 | 24 | signal peptide |
| `binsulin-seq-clean.txt` | 25–54 | 30 | B chain |
| `cinsulin-seq-clean.txt` | 55–89 | 35 | C peptide |
| `ainsulin-seq-clean.txt` | 90–110 | 21 | A chain |

Mature insulin is **B chain + A chain** = 51 amino acids; the signal peptide and the
C peptide are cleaved during processing.

**On the molecular weight:** the straightforward calculation gives **6,696.42 Da**
against the real **5,807.63 Da** — a **15.30%** error. The lab script blames
post-translational processing, but most of the gap comes from somewhere else: each
peptide bond loses one water molecule (18.015 Da). Subtracting `18.015 × (n − 1)`
brings the value down to **~5,796 Da** — essentially the accepted figure.

## Module 3 — Functions, files and the system

| # | File | What it does |
|---|---|---|
| 124 | `cifra-de-cesar` | Encrypts and decrypts with functions; doubled alphabet, key 1–25 |
| 126 | `manipulador-json` | Module reads `files/insulin.json`, computes weight and percent error |
| 128 | `administracao-de-sistema` | `os.system()` and `subprocess.run()` running Bash |
| 129 | `depurador` | Short script to practise breakpoints, WATCH and step over |

Two architecture lessons in the cipher: **reuse** `encryptMessage` to decrypt by
passing a negative key instead of rewriting the logic; and **a function does not run
by itself** — without calling `runCaesarCipherProgram()` at the end, nothing happens.

In system administration, the difference that matters: `os.system()` takes a string,
`subprocess.run()` takes an argument list — and that is the recommended one, because
it avoids shell interpretation.

## Module 4 — Debugging

Four versions of the cipher, each with one bug. All four fixed versions live in
`lab-130`, and each bug teaches a different class of failure:

| Bug | Symptom | Cause | Fix |
|---|---|---|---|
| 1 | `TypeError: unsupported operand type(s) for +` | adds `int` to `str`; the key arrives from `input()` as text | `int(cipherKey)` |
| 2 | message only partially encrypted | missing `message.upper()`; lowercase letters pass through | apply `upper()` before the loop |
| 3 | decryption returns scrambled text | computes a negative `decryptKey` then calls `encryptMessage` with `cipherKey` | pass `decryptKey` |
| 4 | output shows the encrypted text | the final `print` shows `myEncryptedMessage` under a "decrypted" label | print `myDecryptedMessage` |

Bug 1 crashes loudly; bugs 2 and 4 return wrong results in silence — the dangerous
kind.

## Fixes compared with the original material

The lab guide was machine-translated and carried three problems:

1. **`verdadeiro` and `falso`** appeared as if they were Python code. The correct
   syntax is `True` and `False`.
2. **"Carga"** appeared where `load` belongs (`json.Carga` instead of `json.load`),
   and "arquivo" where `file` belongs.
3. **The 15.30% molecular weight error** is presented as a limitation of the
   program, but the main cause is the water lost at every peptide bond.

## Organisation notes

- `lab-124.py` was an **exact duplicate** of `lab-122.py` (same md5) and was removed.
- Some files the labs reference were missing from the repository: `jsonFileHandler.py`,
  `calc_weight_json.py`, `files/insulin.json` and the lab 09 README. They were
  written following the same pattern as the rest — Portuguese summary, analogy and
  English equivalent at the top.
- The lab files arrived in a flat `documents/` folder named `lab-NNN.py` and were
  reorganised by module, keeping the original number in the file name.

---

Course: *Introduction to Programming* — AWS Training and Certification.
