while True:
    salario = input("Qual o slario do funcionario?: ")
    if salario.isdecimal():
        salario = float(salario)
        break
    else:
        print("Só é aceito numeros reais trocando a virgula pelo ponto, o padrão americano")

if salario > 1550:
    print(f"O salario receberá um aumento de 10%, ou seja, ele irá receber: R${salario*1.1:.2f}")
else:
    print(f"O salario receberá um aumento de 17%, ou seja, ele irá receber: R${salario*1.17:.2f}")