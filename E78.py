"""Crie um programa que gera um dicionário a partir de um valor digitado pelo usuário, de modo que
serão exibidos todos valores antecessores a este número multiplicados por eles mesmo. Supondo que
o usuário tenha digitado 4, a saída deve ser {1:1, 2:4, 3:9, 4:16}:"""

num = int(input("Digite um número: "))

dicionario = dict()

for i in range(1, num + 1):
    dicionario[i] = i*i

print(dicionario)



