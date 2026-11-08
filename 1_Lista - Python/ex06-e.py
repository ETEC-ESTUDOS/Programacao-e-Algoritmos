valor = float(input("Qual o valor, antes do acréscimo, da sua prestação?: "))
taxa = float(input("Qual o valor da taxa em porcentagem?: "))
tempo = float(input("A quanto tempo você esta devendo?: "))

prestacao = valor + (valor *(taxa/100) * tempo)

print(f"O valor que você esta denvendo é de: R${prestacao}")