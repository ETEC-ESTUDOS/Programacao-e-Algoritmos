################################################################
# Descrição: Escrever um programa que leia 25 elementos
# (valores reais) para temperaturas em graus Celsius e armazene
# esses valores em uma matriz A de uma dimensão do tipo vetor.
# Construir uma matriz B de mesmo tipo e dimensão, em que cada
# elemento da matriz B deve ser a conversão da temperatura em
# graus Fahrenheit do elemento correspondente da matriz A.
# Apresentar os elementos das matrizes A e B.
#
# Parâmetros de entrada: 25 valores reais de temperaturas em
# graus Celsius.
# Valores de saída: Matrizes A e B contendo as temperaturas
# em graus Celsius e Fahrenheit, respectivamente.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
matrizA = []
matrizB = []
for i in range(25):
    temp = float(input(f"Digite a {i + 1}ª temperatura em Celsius: "))
    matrizA.append(temp)
for i in range(len(matrizA)):
    f = (matrizA[i] * 9 / 5) + 32
    matrizB.append(f)
print("Matriz A (Celsius):", matrizA)
print("Matriz B (Fahrenheit):", matrizB)