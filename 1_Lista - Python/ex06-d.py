kmL = 12
tempGasto = int(input("Qual foi o tempo gasto na viagem?: "))
veloMedia = int(input("Qual foi sua velocidade media?: "))
dist = tempGasto * veloMedia
litragem = dist / kmL


print(f"Tendo um carro gastando {kmL}km/L e andando por {tempGasto}h na velocidade media de {veloMedia}km/h, temos que você andou {dist}KM, gastando no total {litragem:.2f}L de combustivel.")