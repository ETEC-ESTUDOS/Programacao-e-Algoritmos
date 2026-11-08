maior = 0
maiorPeso = 0
menor = 0
menorPeso = 10*100

for i in range(1,91):
    code = input(f"Qual é o codigo do {i}° boi?: ")
    peso = float(input(f"Qual o peso do {i}° boi?: "))
    if peso > maiorPeso:
        maior = code
        maiorPeso = peso
    if peso < menorPeso:
        menor = code
        menorPeso = peso

print(f"O boi com maior peso é o: {maior}")
print(f"O boi com menor peso é o: {menor}")