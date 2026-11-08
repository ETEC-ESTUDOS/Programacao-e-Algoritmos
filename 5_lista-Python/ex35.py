import random
print("Bem vindo a sua calculadora!")
n1 = int(input("Qual o primeiro numero? "))
n2 = int(input("Qual o segundo numero? "))

while True:
    print("Qual a operação que você quer fazer:\n     [1] - Somar\n     [2] - Multiplicar\n     [3] - Subtrair\n     [4] - Maior\n     [5] - Novos Números\n     [6] - Sair do Programa")
    esc = input("O que você quer fazer?: ")
    if esc == "1":
        print(f"O numero {n1} mais o {n2} é igual a {n1+n2}")
        break
    elif esc == "2":
        print(f"O numero {n1} mais o {n2} é vezes a {n1 * n2}")
        break
    elif esc == "3":
        print(f"O numero {n1} mais o {n2} é menos a {n1 - n2}")
        break
    elif esc == "4":
        if n1 > n2:
            print(f"O numero {n1} é maior que o numero {n2}")
        elif n2 > n1:
            print(f"O numero {n2} é maior que o numero {n1}")
        else:
            print("Valor iguais!")
        break
    elif esc == "5":
        print(f"O novos numeros seram {random.randint(1,100),random.randint(1,100),random.randint(1,100)}")
        break
    elif esc == "6":
        break
    else:
        print("Valor Invalido! Tente Novamente...")
