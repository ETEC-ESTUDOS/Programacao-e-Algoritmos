idade = int(input("Qual é sua idade?: "))

if 1 <= idade <= 4:
    print(f"Você tem {idade} anos de idade e pertence a categoria: BEBÊ")
elif 5 <= idade <= 7:
    print(f"Você tem {idade} anos de idade e pertence a categoria: INFANTIL A")
elif 8 <= idade <= 11:
    print(f"Você tem {idade} anos de idade e pertence a categoria: INFANTIL B")
elif 12 <= idade <= 13:
    print(f"Você tem {idade} anos de idade e pertence a categoria: JUVENIL A")
elif 14 <= idade <= 17:
    print(f"Você tem {idade} anos de idade e pertence a categoria: JUVENIL B")
elif 18 <= idade <= 39:
    print(f"Você tem {idade} anos de idade e pertence a categoria: ADULTOS")
else:
    print(f"Você tem {idade} anos de idade e pertence a categoria: SENIOR")