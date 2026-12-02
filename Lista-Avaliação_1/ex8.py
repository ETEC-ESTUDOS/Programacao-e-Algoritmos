################################################################
# Descrição: Elaborar um programa que leia 15 elementos reais
# para uma matriz A de uma dimensão. Construir uma matriz B
# de mesmo tipo e dimensão, dividindo por 2 os elementos de
# índice par e multiplicando por 1.5 os elementos de índice
# ímpar da matriz A.
#
# Parâmetros de entrada: 15 valores reais para a matriz A.
# Valores de saída: Elementos da matriz B.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
matrizA = []
for i in range(15):
    num = float(input(f"Qual o {i + 1}°: "))
    matrizA.append(num)
matrizB = []
for j in range(len(matrizA)):
    num = matrizA[j]
    if num % 2 == 0:
        matrizB.append(num/2)
    else:
        matrizB.append(num * 1.5)

print("A matriz B fica assim:")
print(matrizB)