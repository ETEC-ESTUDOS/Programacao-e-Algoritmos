from datetime import date

maiores = 0
menores = 0

for i in range(7):
    nascimento = int(input("Qual seu ano de nascimento? "))
    if nascimento - date.today().year >= 18:
        maiores+=1
    else:
        menores+=1

print(f"Destas 7 pessoas, {maiores} pessoas são maiores de idade e {menores} são menores de idade!")