while True:
    n1 = input("Primeiro Numero:")
    n2 = input("Segundo Numero:")

    if n1.isdigit() and n2.isdigit():
        int(n2)
        int(n1)
        break
    else:
        print(f"digite apenas numeros inteiros!")

if n1 > n2:
    print(f"O numero {n1}, o primeiro digitado, é maior que o numero {n2}, o segundo a ser digitado")
elif n2 > n1:
    print(f"O numero {n2}, o segundo numero digitado, é maior que o numero {n1}, o primeiro numero digitado")
else:
    print(f"Os dois numeros são iguais, sendo ele: {n2}")
