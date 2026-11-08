produto = float(input("Qual o valor do produto?: R$"))

print(f"Seu novo preço com o desconto de 7% é de: R${produto*0.93:.2f}".replace(".",","))
