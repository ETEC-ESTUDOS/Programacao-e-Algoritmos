velo = float(input("Qual a velocidade:?: "))

if velo > 80:
    print(f"Vocêfoi multado, VOCÊ ULTRAPASOU O LIMITE")
    print(f"Você irá pagar: R${(velo - 80) * 7}")
else:
    print("Você esta dentro do limite de velocidade")