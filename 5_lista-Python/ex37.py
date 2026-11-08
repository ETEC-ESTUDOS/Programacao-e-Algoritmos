n = 0
nDigitados = 0
soma = 0
while n != 999:
    n = int(input("Digite um numero: "))
    soma += n
    nDigitados += 1

print(f"Foram digitados {nDigitados}, e a sima de todos eles é de {soma}")