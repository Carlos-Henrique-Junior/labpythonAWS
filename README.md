# labpythonAWS

Resumo do curso **Introduction to Programming** da AWS, em Python 3.
Este repositório é só documentação: o que cada laboratório ensina, as decisões de
código que importam e os erros que o roteiro faz você encontrar.

O material original roda em um laboratório da AWS — instância EC2 com VS Code
Server, acesso por `LabIDEURL` e `LabIDEPassword`, e **sem persistência**: ao
encerrar, a máquina é destruída. Por isso o valor do curso está no que fica
registrado, não nos arquivos que desaparecem.

---

## Módulo 1 — Fundamentos (Python Basics)

**1. Hello, World.** Criar o arquivo `.py`, salvar em `/home/ec2-user/environment`
e executar com `python3 arquivo.py`. `print()` é a saída padrão.

**2. Tipos numéricos.** `int`, `float`, `complex` (com `j`) e `bool`. `type()`
revela o tipo; `str()` faz o *casting* necessário para concatenar número com texto.
Detalhe que o roteiro destaca: `bool` é um `int` disfarçado — `True` é 1, `False`
é 0.

**3. Strings.** Concatenação com `+`, leitura com `input()` e formatação com
`"{}, você gosta de {} {}!".format(...)`. `input()` pausa o programa até o ENTER.

**4. Listas, tuplas e dicionários.** `list` é mutável e indexada por posição
(começa em 0); `tuple` é imutável, definida com parênteses; `dict` troca a posição
por chave nomeada.

**5. Categorizar valores.** Lista aceita tipos misturados — coisa que muitas
linguagens não permitem. O `for` percorre e `type()` mostra o tipo de cada item.

**6. Tipos compostos.** Dicionário dentro de lista, alimentado por um CSV. A lição
central é o **`copy.deepcopy`**: sem ele, todas as entradas apontam para o mesmo
dicionário e o inventário termina com o último carro repetido — o Python copia a
referência, não o conteúdo.

**7. Condicionais.** `if` / `else` / `elif` e a comparação com `==`. Só um caminho
executa: ao encontrar a primeira condição verdadeira, o Python ignora o resto.

**8. Loops.** `while` com condição de parada (jogo de adivinhar número com
`random.randint`) e `for` com `range(0, 11)` — que imprime até **10**, porque o
limite superior não é incluído. É o erro de um a menos mais comum.

**9. Repositório Git.** Laboratório sem código: conta no GitHub, repositório
privado com README, upload de arquivos e download em zip.

---

## Módulo 2 — Aplicação real: insulina humana

A **pré-proinsulina humana** tem 110 aminoácidos. O arquivo do NCBI vem sujo:
cabeçalho `ORIGIN`, numeração de linha, espaços e `//` no fim.

**10. Preparar a análise.** Limpar o texto — manualmente ou por regex — e conferir
que sobraram 110 caracteres. Depois separar as cadeias:

| Arquivo | Aminoácidos | Tamanho | O que é |
|---|---|---|---|
| `lsinsulin-seq-clean.txt` | 1–24 | 24 | sequência sinal |
| `binsulin-seq-clean.txt` | 25–54 | 30 | cadeia B |
| `cinsulin-seq-clean.txt` | 55–89 | 35 | peptídeo C |
| `ainsulin-seq-clean.txt` | 90–110 | 21 | cadeia A |

A insulina madura é **cadeia B + cadeia A** = 51 aminoácidos; a sequência sinal e
o peptídeo C são cortados no processamento.

O roteiro ainda provoca uma decisão de engenharia: automatizar a limpeza vale a
pena para um arquivo? Não. Vale para mil. É a discussão de escopo contra tempo.

**11. Sequência como string e peso numérico.** A sequência vira variável `str` e o
peso é somado aminoácido por aminoácido.

**12. Peso molecular com compreensão de dicionário.** Conta cada aminoácido com
`count()`, multiplica pelo peso e soma. O resultado é **6.696,42 Da** contra os
**5.807,63 Da** reais — erro de **15,30%**, calculado como
`(|medido − aceito| / aceito) × 100`.

O roteiro atribui a diferença a ligações e processamento pós-traducional. Na
prática, a maior parte vem de outro lugar: cada ligação peptídica perde uma
molécula de água (18,015 Da). Descontando `18,015 × (n − 1)`, o valor cai para
**~5.796 Da** — praticamente o gabarito.

**13. Carga líquida por pH.** Calcular a carga da insulina de pH 0 a 14. Só sete
aminoácidos contribuem (Y, C, K, H, R, D, E), cada um com seu `pKR`: carga positiva
dos básicos (K, H, R) menos a negativa dos ácidos (Y, C, D, E), em um `while` que
incrementa o pH. É a ponte entre química e código — a fórmula de Henderson-Hasselbalch
virando loop.

---

## Módulo 3 — Funções, arquivos e sistema

**14. Cifra de César com funções.** O programa é quebrado em funções pequenas:
`getDoubleAlphabet` (alfabeto duplicado para permitir o deslocamento), `getMessage`,
`getCipherKey`, `encryptMessage`, `decryptMessage` e `runCaesarCipherProgram`.

Duas lições de arquitetura: **reutilizar** `encryptMessage` para descriptografar
passando a chave negativa, em vez de reescrever a lógica; e **função não roda
sozinha** — o programa não faz nada até alguém chamar `runCaesarCipherProgram()`.

**15. Manipulador de arquivo JSON.** Dois arquivos: `jsonFileHandler.py`, módulo com
`readJsonFile()` protegido por `try/except IOError`, e `calc_weight_json.py`, que
importa esse módulo, lê `files/insulin.json`, calcula o peso molecular e imprime o
percentual de erro. Primeiro contato com dado separado do código — a semente de
qualquer pipeline.

**16. Administração de sistemas.** `os.system("ls")` e
`subprocess.run(["ls", "-l", "README.md"])`, além de `uname -a` e `ps -x`. A
diferença que importa: `os.system()` recebe string, `subprocess.run()` recebe lista
de argumentos — e é o recomendado, porque evita interpretação de shell.

**17. Depurador.** Pontos de interrupção, `WATCH` de variáveis, *step over* e
*continue* no VS Code, e o `pdb` para andar linha a linha.

---

## Módulo 4 — Depurar a cifra de César

Quatro versões do mesmo programa, cada uma com um bug diferente. É o melhor
exercício do curso, porque cada bug ensina uma classe de erro:

**Bug 1 — `TypeError: unsupported operand type(s) for +: 'int' and 'str'`.**
`newPosition = position + cipherKey` soma inteiro com texto: a chave vem de
`input()` como string. Correção: `int(cipherKey)`.

**Bug 2 — mensagem parcialmente cifrada.** Falta `message.upper()` antes do loop.
Só as maiúsculas são deslocadas; minúsculas passam intactas. O programa não estoura,
só entrega resultado errado — o tipo de bug mais perigoso.

**Bug 3 — descriptografia devolve texto trocado.** `decryptMessage` calcula
`decryptKey = -1 * int(cipherKey)` e depois chama `encryptMessage` **com
`cipherKey`**, ignorando a chave negativa. Cifra de novo em vez de decifrar.

**Bug 4 — a saída impressa é a mensagem cifrada.** O `print` final exibe
`myEncryptedMessage` sob o rótulo "Decrypted Message". O cálculo está certo; a
variável impressa é a errada.

Os quatro juntos cobrem o que se vê na prática: erro que estoura, erro que
silencia, erro de variável trocada e erro de lógica.

---

## Correções em relação ao material original

O roteiro foi traduzido automaticamente e traz três problemas que valem registrar:

1. **`verdadeiro` e `falso`** aparecem como se fossem código Python. A sintaxe
   correta é `True` e `False`.
2. **"Carga"** aparece onde deveria ser `load` (`json.Carga` em vez de `json.load`),
   e "arquivo" onde deveria ser `file`.
3. **O erro de 15,30% no peso molecular** é apresentado como limitação do programa,
   mas o motivo principal é a água perdida em cada ligação peptídica — corrigindo
   isso, o valor chega a ~5.796 Da.

---

Curso: *Introduction to Programming* — AWS Training and Certification.
