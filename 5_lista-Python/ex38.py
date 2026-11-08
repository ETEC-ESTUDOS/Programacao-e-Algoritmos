maior = 0
menor = 10**100
soma = 0
n= int(input("Digite um numero: "))

while True:
    soma += n
    if maior < n:
        maior = n
    if menor > n:
        menor = n
    
    continuar = input("Quer continuar? [S/N]:").upper()
    if continuar == "S":
        n= int(input("Digite um numero: "))
    elif continuar == "N":
        break

