#Vinicius Duarte

nome = input("Qual o nome do cliente?: ")
while True:
    idade = input("Qual a idade do cliente?: ")
    VT = input("Qual o valor total da compra?: ")

    if VT.isdecimal() and idade.isdigit():
        idade = int(idade)
        VT = float(VT)
        break
    else:
        print("Valor invalido, troque toda e qual quer virgula por pontos")

if idade < 18:
    print("Venda nã permitida para menores de idade")
else:
    if VT < 100:
        print(f"Olá,{nome}! Sua compra não recebeu desconto")
    elif 100 <= VT <= 500:
        print(f"Olá, {nome}! Você recebeu 10% de desconto. Você irá pagar: R${VT*0.9:.2f}")
    else:
        print(f"Olá, {nome}! Você recebeu 20% de desconto. Você irá pagar: R${VT * 0.8:.2f}")