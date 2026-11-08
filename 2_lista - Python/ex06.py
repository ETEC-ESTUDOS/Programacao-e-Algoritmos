reais = float(input("Quanto você tem na carteira em reais?: "))
cotacao = float(input("Qual a cotação do dolar?: "))

dolares = (reais*cotacao)

print(f"A quantia de reais que você tem em dolares, tendo o valor de R${cotacao}, é de: R${dolares:.2f}".replace(".",","))