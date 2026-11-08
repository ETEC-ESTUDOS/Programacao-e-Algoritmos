sMasc = 0
sFemi = 0

for i in range(1,16):
    sexo = input("Qual o seu sexo?: ").lower()
    salario = float(input("Qual seu salario?: "))
    if sexo == 'masculino' or sexo == 'masc':
        sMasc += salario
    elif sexo == "feminino" or sexo == 'femi':
        sFemi += salario
    else:
        print("Seu sexo não é existente, não será contablizado...")