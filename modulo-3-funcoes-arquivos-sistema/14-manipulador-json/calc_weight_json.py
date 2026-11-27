# ==============================================================================
# 1. RESUMO GERAL (PT-BR)
# ==============================================================================
# O que esse codigo faz: programa principal do laboratorio de manipulacao de
# arquivo. Ele importa o modulo `jsonFileHandler`, le `files/insulin.json`,
# confere se os dados chegaram e, se chegaram, calcula o peso molecular da
# insulina somando (quantidade de cada aminoacido x peso daquele aminoacido).
# No fim, compara com o peso real aceito (5807.63 Da) e mostra o percentual de
# erro.
#
# Analogia do dia a dia: e como uma receita que primeiro vai ao armario buscar a
# lista de ingredientes e seus pesos (o JSON), confere se a lista veio mesmo, e
# so entao soma tudo na balanca para chegar ao total da receita.
#
# Diferenca em relacao ao laboratorio 11: la os pesos estavam escritos dentro do
# codigo; aqui eles vem de um arquivo separado. Mudou o dado, nao o codigo.
#
# ==============================================================================
# 2. ENGLISH SUMMARY
# ==============================================================================
# What this code does: main program of the file handling lab. It imports the
# `jsonFileHandler` module, reads `files/insulin.json`, checks that data came
# back, then computes insulin's molecular weight by summing (amino acid count x
# amino acid weight) and prints the percentage error against the accepted value.
# ==============================================================================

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
