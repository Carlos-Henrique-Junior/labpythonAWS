# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: e um modulo (um arquivo feito para ser importado por
# outro). Ele expoe uma unica funcao, `readJsonFile(fileName)`, que abre um
# arquivo JSON, interpreta o conteudo e devolve o resultado como dicionario do
# Python. Se o arquivo nao existir ou nao puder ser lido, a funcao avisa no
# console e devolve uma string vazia, sem derrubar o programa que a chamou.
#
# Analogia do dia a dia: e como um balcao de achados e perdidos. Voce entrega o
# nome do arquivo (o protocolo), o balcao busca a caixa, abre e devolve o
# conteudo organizado. Se a caixa nao existir, ele avisa "nao encontrei" e
# devolve as maos vazias, em vez de fechar o balcao.
#
# Por que existe: separar a leitura do arquivo do calculo deixa o programa
# principal menor e permite reaproveitar a leitura em qualquer projeto que
# precise ler JSON.
#
# ==============================================================================
# 2. ENGLISH SUMMARY
# ==============================================================================
# What this code does: this is a module meant to be imported. It exposes a single
# function, `readJsonFile(fileName)`, which opens a JSON file, parses it, and
# returns the content as a Python dictionary. If the file cannot be opened, it
# prints a message and returns an empty string instead of crashing the caller.
# ==============================================================================

import json


def readJsonFile(fileName):
    # Comeca com string vazia: e o valor devolvido quando a leitura falha.
    data = ""
    try:
        with open(fileName) as json_file:
            # json.load le o arquivo e devolve dict/list do Python.
            data = json.load(json_file)
    except IOError:
        # Arquivo inexistente ou sem permissao de leitura cai aqui.
        print("Could not read file")
    return data
