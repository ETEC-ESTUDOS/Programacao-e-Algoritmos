'''Construir um programa que calcule e apresente em metros por segun-
do o valor da velocidade de um projétil que percorre uma determina
distância em quilômetros a um determinado espa\o de tempo em
minutos. Utilize a fórmula VELOCIDADE ~ (DISTANCIA * 1000) /
(TEMPO * 60).'''

dist = float(input("Qual é a distancia percorrida?: "))
temp = float(input("Qual é o tempo decorrido, em minutos?: "))
velo = (dist * 1000)/(temp *60)

print(f"O velocidade do projetil em m/s é de: {velo:.2f}")