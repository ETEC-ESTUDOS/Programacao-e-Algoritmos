################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma
# dimensão com dez elementos inteiros. Construir uma matriz C
# de duas dimensões com três colunas, sendo a primeira coluna
# da matriz C formada pelos elementos da matriz A somados
# com 5, a segunda coluna seja formada pelo valor do cálculo
# da fatorial de cada elemento correspondente da matriz A
# e a terceira e última coluna pelos quadrados dos elementos
# correspondentes da matriz A. Apresentar a matriz C.
#
# Parâmetros de entrada: 10 valores inteiros não negativos.
# Valores de saída: Matriz C bidimensional com 10 linhas e
# 3 colunas, contendo os valores somados com 5, seus
# respectivos fatoriais e quadrados.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
matrizC = []
for i in range(10):
    while True:
        num = int(input("Digite um número inteiro: "))
        if num >= 0:
            matrizA.append(num)
            break
        print("Digite um número não negativo.")
for num in matrizA:
    soma = num + 5
    quadrado = num ** 2
    fatorial = 1
    for i in range(1, num + 1):
        fatorial *= i
    matrizC.append([soma, fatorial, quadrado])
print("Matriz C:")
for linha in matrizC:
    print(linha)