termo1 = float(input("Qual o primeiro termo da PA?: "))
razao = float(input("Qual a razão desta PA?: "))

atual = termo1

for i in range(1,11):
    print(atual)
    atual += razao
