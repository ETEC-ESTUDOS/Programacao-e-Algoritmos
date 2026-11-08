negativos = 0
s = 0
for i in range(1,41):
    num = float(input("Digite um numero real: "))
    if num < 0:
        negativos += 1
    else:
        s += num

media = s/(40-negativos)

print(f"Dos numeros digitados, são negativos {negativos} deles e a media dos numeros positivos é de {media}")