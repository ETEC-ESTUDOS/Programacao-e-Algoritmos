################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma
# dimensão com seis elementos do tipo real. Construir uma
# matriz B, em que cada posição de índice ímpar da matriz B
# deve ser atribuída com um elemento de índice par existente
# na matriz A e cada posição de índice par da matriz B deve
# ser atribuída com um elemento de índice ímpar existente na
# matriz A. Apresentar os elementos das duas matrizes.
#
# Parâmetros de entrada: 6 valores reais para a matriz A.
# Valores de saída: Matrizes A e B, sendo a matriz B formada
# pela troca dos elementos de índices pares e ímpares.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizB = []
for i in range(6):
    num = float(input("Digite um número: "))
    matrizA.append(num)
for i in range(6):
    if i % 2 == 0:
        matrizB.append(matrizA[i + 1])
    else:
        matrizB.append(matrizA[i - 1])
print("Matriz A:", matrizA)
print("Matriz B:", matrizB)