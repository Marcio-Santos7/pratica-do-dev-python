"""Crie uma calculadora simples de 4 operações (soma, subtração, multiplicação e divisão) usando apenas de estrutura de código orientada 
a objetos"""

class Calculadora:
    
    def soma(self, num1, num2):
        return num1 + num2
    
    def subtracao(self, num1, num2):
        return num1 - num2
    
    def multiplicacao(self, num1, num2):
            return num1 * num2
    
    def divisao(self, num1, num2):
            return num1 / num2

n1 = Calculadora()
        
print(n1.soma(9, 2))
print(n1.subtracao(9, 2))
print(n1.multiplicacao(9, 2))
print(n1.divisao(8, 2))



