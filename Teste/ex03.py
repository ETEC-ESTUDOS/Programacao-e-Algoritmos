while True:
    preco = input("Qual o valor de compra do produto?: R$")
    if preco.isdecimal():
        preco = float(preco)
        break
    else:
        print("Valor invalido, troque toda e qual quer virgula por pontos")

if preco < 20:
    print(f"Você irá vender por R${preco*1.45:.2f} por ser um valor menor que 20")
else:
    print(f"Você irá vender por R${preco*1.3:.2f} por ser um valor maior ou igual a 20")