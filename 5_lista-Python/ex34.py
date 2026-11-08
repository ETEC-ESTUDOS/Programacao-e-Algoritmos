while True:
    sexo = input("Qual seu sexo?[M/F] ").lower()

    if sexo == "m":
        print("Você é homi!")
        break
    elif sexo == "f":
        print("Você é muié!")
        break
    else:
        print("Você é burro!")