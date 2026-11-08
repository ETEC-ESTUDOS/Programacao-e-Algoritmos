sAge = 0
for i in range(1,21):
    nome = input("Qual seu nome?: ")
    age = int(input("Qual a sua idade?: "))
    print(f"Prazer, {nome} de {age} anos")
    sAge += age

media = sAge/20

print(f"A media da idade dos jovens apresentados é de: {media}")