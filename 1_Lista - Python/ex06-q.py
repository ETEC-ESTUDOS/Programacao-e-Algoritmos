'''Elaborar um programa que calcule e apresente o valor da área de uma
circunferência (variável A). Para tanto, o programa deve solicitar
o valor do raio (variável R) fazer uso da fórmula de cálculo
A ~ 3.14159 * R ^ 2.'''


r= float(input("Qual o raio da circunferencia?: "))
A = 3.14159 * r ** 2

print(f"O valor da area desta circunferencia é de: {A}")