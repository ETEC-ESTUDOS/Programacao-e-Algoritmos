################################################################
# Descrição: Construir um programa que leia uma matriz A de
# uma dimensão do tipo vetor com 30 elementos do tipo inteiro.
# Ao final do programa, apresentar a quantidade de valores
# pares e ímpares existentes na referida matriz.
#
# Parâmetros de entrada: 30 valores inteiros.
# Valores de saída: Quantidade de valores pares e ímpares
# existentes na matriz A.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

matrizA = []
for i in range(30):
    num = int(input("Digite um Numero: "))
    matrizA.append(num)

pares = impares = 0
for i in range(len(matrizA)):
    if matrizA[i] % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Dos numeros digitados {pares} são pares e {impares} são impares")