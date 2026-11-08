p = float(input("Qual a quantia em quilos trazidos em peixe, troque virgulas por pontos?: "))
if p > 50:
    E = p - 50
else:
    E = 0

m = E * 15.90

if E == 0:
    m = "ZERO"
    E = "ZERO"
    print(f"Você tem {p}Kg em peixes, execendo em {E}Kg as normas e tendo um total de R${m} a pagar")
    print(f"Peso Dentro dos limites estabelecidos")

else:
    print(f"Você tem {p}Kg em peixes, execendo em {E:.2f}Kg as normas e tendo um total de R${m:.2f} a pagar")
    print(f"Peso Fora dos limites estabelecidos")

