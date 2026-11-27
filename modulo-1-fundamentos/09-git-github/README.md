# Laboratório 09 — criar um repositório Git

Este é o único laboratório do módulo sem código: ele ensina o fluxo de
versionamento, e o resultado dele é o próprio repositório onde estes arquivos
estão.

## O que o roteiro pede

1. Baixar os arquivos dos laboratórios anteriores (zip) e extrair na máquina.
2. Criar conta no GitHub.
3. Ler o guia *Hello World* do GitHub.
4. Criar um repositório **privado**, inicializado com README.
5. Subir os arquivos pelo botão *Upload files*.
6. Baixar o repositório em zip e conferir o conteúdo extraído.

## Como este repositório realmente foi feito

O caminho do roteiro (upload manual pelo navegador) funciona, mas perde
histórico: cada upload vira um commit sem mensagem útil e não há como voltar
atrás com precisão.

Aqui foi pelo caminho profissional:

```bash
# no ambiente do laboratório
gh auth login --hostname github.com --git-protocol https --web
gh repo clone Carlos-Henrique-Junior/labpythonAWS
cd labpythonAWS
# copiar os arquivos do laboratório
git add -A
git commit -m "feat: projeto completo dos laboratórios"
git push origin main
```

A diferença prática aparece depois: `git log` mostra o que mudou e quando, e
`git diff` mostra exatamente o que mudou em cada arquivo.

## Conceitos que ficam deste laboratório

- **Repositório** é o projeto com todo o histórico, não só a pasta atual.
- **Commit** é uma foto do estado, com mensagem e autor.
- **Remote** é a cópia no GitHub; `push` envia, `pull` traz.
- **Autenticação** por OAuth de dispositivo (`gh auth login --web`) evita
  colar token em máquina de terceiro — e a instância do laboratório é destruída
  no fim, então a credencial morre junto.
