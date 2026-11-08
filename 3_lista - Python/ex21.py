print(" 1– à vista dinheiro/cheque;\n 2– à vista no cartão;\n 3– em até 2x no cartão;\n 4– 3x ou mais no cartão")
preco = float(input("Qual o preço do produto(Sem decrescimos)? "))
pagamento = input("Qual será a forma de pagamento? ")

if pagamento == "1":
    preco = preco*0.9
    print(f"Você irá pagar R${preco:.2f} pelo produto com esta forma de pagamento")
elif pagamento == "2":
    preco = preco*0.95
    print(f"Você irá pagar R${preco:.2f} pelo produto com esta forma de pagamento")
elif pagamento == "3":
    print(f"Você irá pagar R${preco:.2f}, no total, pelo produto com esta forma de pagamento")
elif pagamento == "4":
    preco = preco*1.2
    print(f"Você irá pagar R${preco:.2f}, no total, pelo produto com esta forma de pagamento")
else:
    print('Valor invalido, execute denovo!')