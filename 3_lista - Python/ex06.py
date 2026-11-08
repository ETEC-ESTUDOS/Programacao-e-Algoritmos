nome = input("Qual seu nome?: ")
pr1 = float(input("Qual a nota na primeira prova?: "))
pr2 = float(input("Qual a nota na segunda prova?: "))
media = (pr1+pr2)/2
print(f"{nome}, você tirou {pr2} na 2°prova, ficou com a media de {media}")
if media >= 7:
    print(f"Ou seja, AP(Aprovado)")
elif 3 <= media < 7:
    print(f"Ou seja, PF(Prova Final)")
else:
    print(f"Ou seja, RP(Reprovado)!")