while True:
    dist = input("Qual a distancia da viagem?: ")
    if dist.isdecimal():
        dist = float(dist)
        break
    else:
        print("Somente aceito valor reais trocando a virgula por ponto, o modelo americano")

if dist <= 200:
    print(f"O valor desta viagem de {dist}Km é de: R${dist*0.5}")
else:
    print(f"O valor desta viagem de {dist} é de: R${dist*0.45}")