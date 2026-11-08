'''Elaborar um programa que apresente o valor da conversão em real (R$)
de um valor lido em dólar (US$). O programa deve solicitar o valor da
cotação do dólar e também a quantidade de dólares disponível com o
usuário. '''

cotacao = float(input("Qual é a cotação do dolar?: "))
quantia = float(input("Quantos dolares você tem?: "))

print(f"Você tem R${quantia*cotacao}")