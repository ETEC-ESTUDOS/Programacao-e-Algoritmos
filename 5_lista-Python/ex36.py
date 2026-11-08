while True:
    num = input("Qual o numero que você quer fatorial? ")
    if num.isalnum():
        num = int(num)
        break
    else:
        print("Entrada invalida! Tente novamente...")

fatorial = 1
while num >= 1:
    fatorial *= num
    num -= 1

print(f"A fatorial do numero ")