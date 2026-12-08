################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B
# do tipo vetor com 15 elementos inteiros cada. Construir
# duas outras matrizes C e D de mesmo tipo. Cada elemento da
# matriz C deve ser o somatório do elemento correspondente
# da matriz A, e cada elemento da matriz D deve ser o fatorial
# do elemento correspondente da matriz B. Em seguida construir
# uma matriz E, que deve conter a diferença dos elementos das
# matrizes C e D com a soma dos elementos das matrizes A e B.
# Apresentar os elementos da matriz E em ordem crescente.
#
# Parâmetros de entrada: 15 valores inteiros não negativos
# para a matriz A e 15 para a matriz B.
# Valores de saída: Matriz E contendo os resultados das
# operações realizadas em ordem crescente.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizB = []
matrizC = []
matrizD = []
matrizE = []
for i in range(15):
    while True:
        num = int(input("Digite um número para a matriz A: "))
        if num >= 0:
            matrizA.append(num)
            break
        print("Digite um número não negativo.")
for i in range(15):
    while True:
        num = int(input("Digite um número para a matriz B: "))
        if num >= 0:
            matrizB.append(num)
            break
        print("Digite um número não negativo.")
for num in matrizA:
    somatorio = 0
    for i in range(1, num + 1):
        somatorio += i
    matrizC.append(somatorio)
for num in matrizB:
    fatorial = 1
    for i in range(1, num + 1):
        fatorial *= i
    matrizD.append(fatorial)
for i in range(15):
    resultado = (matrizC[i] - matrizD[i]) - (matrizA[i] + matrizB[i])
    matrizE.append(resultado)
matrizE.sort()
print("Matriz E:", matrizE)