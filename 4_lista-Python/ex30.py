smSalario = 0
menorIdade = 10**100
maiorIdade = 0
faixaSalarioFem = 0

pessoas = 0

while True:
    print("\n")
    idade = int(input("Qual a idade dele(a)?: "))
    sexo = input("Qual o sexo dele(a)?: ").lower()
    salario = float(input("Qual o salario dele(a)?: "))
    if idade < 0:
        break
    elif idade < menorIdade:
        menorIdade = idade
        smSalario += salario
        if sexo == "f":
            if salario <= 100:
                faixaSalarioFem += 1
    elif idade > maiorIdade:
        maiorIdade = idade
        smSalario += salario
        if sexo == "f":
            if salario <= 100:
                faixaSalarioFem += 1
    else:
        smSalario += salario
        if sexo == "f":
            if salario <= 100:
                faixaSalarioFem += 1
    pessoas += 1

mediaSalario = smSalario / pessoas

print(f"Nesta região, tem-se uma media salarial de R${mediaSalario}, tem como menor idade {menorIdade} anos e maior idade {maiorIdade} anos e, tambem, uma quantia de {faixaSalarioFem} mulheres ganhando até R$100")