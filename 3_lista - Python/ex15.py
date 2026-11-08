while True:
    valorCasa = input("Qual o valor da casa?: ")
    salario = input("Qual o salario?: ")
    anosPagar = input("em quantos anos pertende pagar?: ")

    if valorCasa.isdecimal() and salario.isdecimal() and anosPagar.isdigit():
        valorCasa = float(valorCasa)
        salario = float(salario)
        anosPagar = int(anosPagar)
        break
    else:
        print("Digite todos os valor que podem ser reais trocando virgulas por pontos, o modo americano")

if (valorCasa / anosPagar) > (salario*0.3):
    print(f"O seu empréstimo foi negado, o valor da prestação mensal, que é de {salario*0.3:.2f}, excede 30% do seu salario")
else:
    print("Emprestimo Aprovado, Meus parabéns!!!")
