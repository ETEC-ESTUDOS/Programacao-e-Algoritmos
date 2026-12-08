################################################################
# Descrição: Escrever um programa que leia duas matrizes A e B
# do tipo vetor com elementos do tipo STRING, sendo a matriz A
# com 10 elementos e a matriz B com 15 elementos. Construir
# uma matriz C, sendo essa a junção das matrizes A e B.
# Desta forma, a matriz C deve ter a capacidade de armazenar
# 25 elementos. Apresentar os elementos da matriz C,
# em ordem decrescente.
#
# Parâmetros de entrada: 10 strings para a matriz A e
# 15 strings para a matriz B.
# Valores de saída: Matriz C contendo os 25 elementos das
# matrizes A e B em ordem decrescente.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizB = []
matrizC = []
for i in range(10):
    texto = input("Digite um texto para a matriz A: ")
    matrizA.append(texto)
for i in range(15):
    texto = input("Digite um texto para a matriz B: ")
    matrizB.append(texto)
matrizC.extend(matrizA)
matrizC.extend(matrizB)
matrizC.sort(reverse=True)
print("Matriz C:", matrizC)