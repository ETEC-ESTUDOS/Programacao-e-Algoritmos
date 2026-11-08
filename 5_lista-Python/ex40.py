homens = 0
mulheres = 0
somaH = 0
somaM = 0
menorH = 10**100
menorM = 10*100
maiorH = 0
maiorM = 0

while True:
    genero = input("Qual o sexo do funcionario? [M/F]:").upper()
    idade = int(input("Qual a idade dele(a)?: "))

    if genero == "M":
        somaH += idade
        if menorH > idade:
            menorH = idade
        elif maiorH < idade:
            maiorH = idade
    elif genero == "F":
        somaM += idade
        if menorM > idade:
            menorM = idade
        elif maiorM < idade:
            maiorM = idade

    soma += somaM + somaH
    continuar = input("Você deseja continuar? [S/N]:").upper()
    if continuar == "N":
        break


mediaH = somaH/homens
mediaM = somaM/mulheres
media = soma/(homens+mulheres)

print(f"Na empresa, tem-se uma media de idade pera os homens de {mediaH}, e para as mulheres de {mediaM}. Alem disso, há uma media geral de {media}")