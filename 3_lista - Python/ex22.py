from random import randrange
from time import sleep as espere

print("Suas opções são: \n [1] PEDRA \n [2] PAPEL \n [3] TESOURA")
options = ["PEDRA","PAPEL","TESOURA"]

user = int(input("Qual a sua jogada?: "))
user_jogada = options[user - 1]

machine = randrange(1,4)
machine_jogada = options[machine - 1]
#Para deixar mais dinamico e legal de se ver...
print("-=-"*10)
print("JO")
espere(0.5)
print("KEN")
espere(0.5)
print("PO")
print("-=-"*10)

print("A jogada do Computador foi: ", machine_jogada)
print("Se vc não lembra, a sua foi: ", user_jogada, "\n")
espere(0.45)
if machine_jogada == user_jogada:
    print("Empate")
elif machine_jogada == "PEDRA":
    if user_jogada == "TEROURA":
        print(f"O Computador venceu")
    else:
        print(f"Você ganhou")
elif machine_jogada == "PAPEL":
    if user_jogada == "PEDRA":
        print(f"O Computador venceu")
    else:
        print(f"Você ganhou")
elif machine_jogada == "TESOURA":
    if user_jogada == "PAPEL":
        print(f"O Computador venceu")
    else:
        print(f"Você ganhou")       
