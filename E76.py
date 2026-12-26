"""Escreva um programa, uma calculadora simples de 4 operações, onde o usuário escolherá entre
uma das 4 operações (soma, subtração, multiplicação e divisão). Lembrando que o usuário digitará
apenas dois valores, e escolherá apenas uma operação matemática do menu."""

print('Calculadora de 4 Operações')
print('+ -> Soma')
print('- -> Subtração')
print('* -> Multiplicação')
print('/ -> Divisão')

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

operacao = input("Escolha uma operação a realizar (+, -, * ou /): ")


if(operacao == "+"):
    soma = num1 + num2
    print(f'O resultado da soma é: {soma}')
elif(operacao == "-"):
    subtração = num1 - num2
    print(f'O resultado da subtração é: {subtração}')
elif(operacao == "*"):
    multiplicação = num1 * num2
    print(f'O resultado da multiplicação é: {multiplicação}')
elif(operacao == "/"):
    divisão = num1 / num2
    print(f'O resultado da divisão é: {divisão}')
else:
    print("Operação inválida!")

