from math import ceil

larg = float(input("Qual é a largura?: "))
altu = float(input("Qual é a altura?: "))
area = larg * altu

litros = area/2.3

latas = ceil(litros/3.6)

print(f"Você irá precisar de {litros:.2f}L de tinta".replace(".",","))
print(f"Ou seja, considerando latas de 3,6L, você irá precisar de: {latas} Latas de tinta.")