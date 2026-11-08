'''Elaborar um programa que faça a leitura de quatro valores inteiro
(variáveis A, B, C e D). Ao final o programa deve apresentar o resultado
do produto (variável P) do primeiro com o terceiro valor, e o resultado
da soma (variável 5) do segundo com o quarto valor.'''

A = int(input("Digite um valor inteiro:"))
B = int(input("Digite outro valor inteiro:"))
C = int(input("Digite outro valor inteiro:"))
D = int(input("Digite outro valor inteiro:"))

P = A * C
S = B + D

print(f"Resultado do produto do primeiro com o terceiro valor é de: {P}")
print(f"Resultado da soma do segundo com o quarto valor é de: {S}")