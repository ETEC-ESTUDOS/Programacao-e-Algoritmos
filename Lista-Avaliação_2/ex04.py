################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B
# de uma dimensão do tipo vetor com dez elementos inteiros
# cada. Construir uma matriz C de mesmo tipo e dimensão que
# seja formada pela soma dos quadrados de cada elemento
# correspondente das matrizes A e B. Apresentar a matriz C
# em ordem decrescente.
#
# Parâmetros de entrada: 10 valores inteiros para a matriz A
# e 10 valores inteiros para a matriz B.
# Valores de saída: Matriz C contendo a soma dos quadrados
# dos elementos correspondentes em ordem decrescente.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizB = []
matrizC = []
for i in range(10):
    numA = int(input("Digite um número para a matriz A: "))
    matrizA.append(numA)
for i in range(10):
    numB = int(input("Digite um número para a matriz B: "))
    matrizB.append(numB)
for i in range(10):
    resultado = matrizA[i] ** 2 + matrizB[i] ** 2
    matrizC.append(resultado)
matrizC.sort(reverse=True)
print("Matriz C:", matrizC)