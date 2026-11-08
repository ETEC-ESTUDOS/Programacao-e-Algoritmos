c = input("Qual seu codigo?: ")
while True:
    n = input("Quantas horas foram trabalhadas?: ")
    if n.isdecimal():
        n = float(n)
        break
    else:
        n = n.replace(",", ".")
        n = float(n)
        break
e = 0

if n > 50:
    e = n - 50
    print(f"{c} irá ganhar de salario R${(n - e) * 25:.2f} mais um adicional de horas excedidas de R${e * 42:.2f}")
else:
    print(f"{c} irá ganhar de salario R${(n - e) * 25:.2f} e suas horas não excederam o total, ou seja, R$0 adicionais")


c.