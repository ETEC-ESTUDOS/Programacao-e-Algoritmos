################################################################
# Descrição: Construir um programa que leia 15 elementos
# numéricos inteiros em uma matriz A de uma dimensão do tipo
# vetor. Construir uma matriz B de mesmo tipo e dimensão,
# em que cada elemento seja o fatorial do elemento
# correspondente armazenado na matriz A. Apresentar os
# elementos da matriz B ordenados de forma crescente.
#
# Parâmetros de entrada: 15 valores inteiros não negativos.
# Valores de saída: Matriz B contendo os fatoriais dos
# elementos da matriz A em ordem crescente.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizB = []
for i in range(15):
    while True:
        num = int(input("Digite um número inteiro: "))
        if num >= 0:
            matrizA.append(num)
            break
        print("Digite um número não negativo.")
for num in matrizA:
    fatorial = 1
    for i in range(1, num + 1):
        fatorial *= i
    matrizB.append(fatorial)
matrizB.sort()
print("Matriz B:", matrizB)