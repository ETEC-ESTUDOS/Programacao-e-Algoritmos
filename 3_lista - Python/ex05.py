numero = float(input("Qual é o numero?: "))
if numero < 20:
    print(f"O numero {numero} é menor que 20!")
elif numero > 20:
    print(f"O numero {numero} é maior que 20")
else:
    print(f"O numero {numero:.0f} é igual a 20")