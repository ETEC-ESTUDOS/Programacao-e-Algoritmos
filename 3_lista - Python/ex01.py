numero = int(input("Qual é o numero que quer analisar?: "))

if numero % 2 == 0:
    print(f"O numero {numero} é um numero par")
    if numero < 0:
        print(f"E o numero {numero}, tambem, é negativo!")
    else:
        print(f"E o numero {numero}, tambem, é positivo!")
else:
    print(f"O numero {numero} é um numero Impar")
    if numero < 0:
        print(f"E o numero {numero}, tambem, é negativo!")
    else:
        print(f"E o numero {numero}, tambem, é positivo!")
