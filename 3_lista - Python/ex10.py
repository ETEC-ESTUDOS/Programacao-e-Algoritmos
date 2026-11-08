'''Um comerciante comprou um produto e quer vendê-lo com um lucro de 45% se o valor da compra for menor que R$ 20,00 caso contrário, o lucro será de 30%. Faça um algoritmo e o fluxograma que leia o valor do produto e imprima o valor da venda.'''

preco = float(input("Qual foi o valor da compra?: "))

if preco < 20:
    print(f"Você terá que vender por {preco * 1.45} pelo valor ser menor que 20")
else:
    print(f"Você terá que vender por {preco *1.3} pelo valor ser maior ou igual que 20")