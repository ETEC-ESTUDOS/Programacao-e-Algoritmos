divisivel = 0
NDivisivel = 0

for i in range(1,51):
    num = int(input("Digite um numero inteiro: "))
    if num % 3 == 0:
        divisivel += 1
    else:
        NDivisivel += 1

print(f"Dos numeros que você digitou, são divisiveis por 3: {divisivel} numeros     ")
print(f"Dos numeros que você digitou, não são divisiveis por 3: {NDivisivel} numeros")
