n1 = float(input("Digite um numero: "))
n2 = float(input("Digite um outro numero: "))

if n1 > n2:
    print(f"{n1} é maior !")
elif n2 > n1:
    print(f"{n2} é maior !")
else:
    print("Os numeros precisam ser diferentes !")