'''Elabora um programa que apresente o valor da conversão em dólar
(US$) de um valor lido em real (R$). O programa deve solicitar o valor
da cotação do dólar e também a quantidade de reais disponível com
o usuário.'''

cotacao = float(input("Qual é a cotação do dolar?: "))
quantia = float(input("Quantos reais você tem?: "))

print(f"Você tem US${quantia/cotacao:.2f}")