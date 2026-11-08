from datetime import date

year = int(date.today().year)
while True:
    dataNascimento = int(input("Qual seu ano de nascimento? "))

    if dataNascimento > year:
        print("Você não nasceu ainda!")
    elif dataNascimento == year:
        print("Pare de mentir o ano de nascimento!")
    elif dataNascimento < 1926:
        print("Pare de mentir o ano de nascimento!")
    else:
        break

idade = year - dataNascimento

if idade < 18:
    print(f"Você tem {idade} anos")
    print(f"Você ainda tem {18 - idade} anos para se alistar!")
    print(f"Você irá se alistar em {year + (18 - idade)}")
elif idade == 18:
    print(f"Você deve se alistar, você ja tem 18 anos!")
else:
    print(f"Você tem {idade} anos")
    print(f"Você deveria ter se alistado à {idade - 18} anos atrás")
    print(f"Você deveria ter se alistado em {year - (idade - 18)}")
