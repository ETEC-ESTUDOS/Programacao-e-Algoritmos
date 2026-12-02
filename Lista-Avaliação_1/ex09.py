################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B
# de uma dimensão com 12 elementos cada. A matriz A deve
# aceitar apenas valores divisíveis por 2 ou 3, enquanto a
# matriz B deve aceitar apenas valores que não sejam múltiplos
# de 5. O programa deve validar as entradas e construir uma
# matriz C resultante da junção das matrizes A e B.
#
# Parâmetros de entrada: 12 valores válidos para a matriz A
# e 12 valores válidos para a matriz B.
# Valores de saída: 24 elementos da matriz C.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
matrizA = []
matrizB = []
matrizC = []
print("Regras:\n - Os valores para a matriz A devem ser divisiveis por 2 ou 3\n - Os valores para a matriz B devem ser multiplos de 5")
for i in range(12):
    while True:
        numA = float(input(f"Qual o {i + 1}° Valor para a matriz A?: "))
        numB = float(input(f"Qual o {i + 1}° Valor para a matriz B?: "))
        if numB % 5 == 0 and numA % 2 == 0 or numA % 3 == 0:
            matrizA.append(numA)
            matrizB.append(numB)
            break
        else:
            print("\n Você deve seguir as regras antes apresentadas!! \n")

matrizC.extend(matrizA)
matrizC.extend(matrizB)
print("Matriz C(junção das outras duas matrizes) é:")
print(matrizC)