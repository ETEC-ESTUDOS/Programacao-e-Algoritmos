################################################################
# Descrição: Elaborar um programa que leia 20 elementos
# reais representando temperaturas em graus Celsius e
# armazene esses valores em uma matriz A de uma dimensão.
# Ao final, apresentar a menor, a maior e a média das
# temperaturas lidas.
#
# Parâmetros de entrada: 20 temperaturas em graus Celsius.
# Valores de saída: Menor, maior e média das temperaturas.
# Autor: Vinicius Duarte Cenzi Dias
################################################################

temperaturas = []
for i in range(20):
    temp = float(input(f"Qual é o valor da {i + 1}° Temperatura?: "))
    temperaturas.append(temp)

print(f"A maior temperatura é: {max(temperaturas)}")
print(f"A menor temperatura é: {min(temperaturas)}")
print(f"A media das temperaturas é de: {sum(temperaturas)/len(temperaturas)}")