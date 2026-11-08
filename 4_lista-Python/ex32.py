num = int(input("Qual o numero?: "))
contador = 0

for i in range(1,num+1):
    if num % i == 0:
        contador += 1

if contador == 2:
    print(f"O numero {num} é primo!")
else:
    print(f"O numero {num} não é primo!")