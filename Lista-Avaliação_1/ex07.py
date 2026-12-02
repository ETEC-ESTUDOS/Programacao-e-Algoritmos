################################################################
# Descrição: Elaborar um programa que leia uma matriz A do
# tipo vetor com 20 elementos inteiros e construa uma matriz
# B de mesmo tipo e dimensão, sendo cada elemento da matriz B
# o somatório de 1 até o valor do elemento correspondente
# armazenado na matriz A.
#
# Parâmetros de entrada: 20 valores inteiros para a matriz A.
# Valores de saída: Elementos da matriz B.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
matrizA = []
for i in range(20):
    num = int(input(f"Qual o {i + 1}°?: "))
    matrizA.append(num)
matrizB = []
for j in range(len(matrizA)):
    valor = matrizA[j]
    somatorio = 0
    for k in range(valor):
        somatorio += valor
        valor -= 1
    matrizB.append(somatorio)

print("A matriz B fica igual a:")
print(matrizB)