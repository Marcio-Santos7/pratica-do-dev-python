"""Escreva um programa que encontre todos os números que são divisíveis por 7, mas que não são múltiplos de 5, entre 2000 e 2200
(ambos incluídos). Os números obtidos devem ser impressos em sequência, separados por vírgula e em uma única linha:"""

lista = []


for i in range(2000, 2201):
    if (i%7 == 0) and (i%5 != 0):
        lista.append(str(i))

print(','.join(lista))


     