'''Elaborar um programa de computador que calcule e apresente o valor
do volume de uma esfera. Utilize a fórmula VOLUME ~ (4 / 3) *
3.14159 * (RAIO ^ 3)'''


raio = float(input("Qual é o valor do raio da esfera?: "))
volume = (4/3) * 3.14159 * (raio ** 3)


print(f"O volume desta esfera é de: {volume}")