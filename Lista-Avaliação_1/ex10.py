################################################################
# Descrição: Elaborar um programa que leia uma matriz A de
# uma dimensão com dez elementos numéricos inteiros. Apresentar
# o total de elementos ímpares existentes na matriz e o
# percentual de números ímpares em relação à quantidade total
# de elementos armazenados.
#
# Parâmetros de entrada: 10 valores inteiros para a matriz A.
# Valores de saída: Quantidade e percentual de números ímpares.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
matrizA = []
for i in range(10):
    num = int(input(f"Qual o {i + 1}°?: "))
    matrizA.append(num)

qImpar = 0

for i in range(len(matrizA)):
    if matrizA[i] % 2 == 1:
        qImpar += 1

percentual = (qImpar / num) * 100 

print(f"Há no total {qImpar} Impares")
print(f"Representando {percentual}% do total de numeros digitados")