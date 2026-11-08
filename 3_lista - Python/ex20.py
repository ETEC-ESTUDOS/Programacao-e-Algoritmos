print("COLOQUE A ALTURA EM METROS. EX: 1.75, 1.23")
print("TROQUE VIRGULA POR PONTO!")
# Perguntas ao usuario
peso = float(input(f"Qual o seu peso ? "))
altura = float(input(f"Qual a sua altura? "))
# Calculo do IMC
imc = peso/(altura**2) 

# – IMC abaixo de 18,5: Abaixo do Peso
if imc < 18.5:
    print(f"Você esta abaixo do peso ideal para a sua altura")
# – Entre 18,5 e 25: Peso Ideal
elif imc <= 25:
    print(f"Você esta no peso ideal, Parabéns!")
# – 25 até 30: Sobrepeso
elif imc <= 30:
    print(f"Você esta em sobrepeso, TOME CUIDADO")
# – 30 até 40: Obesidade
elif imc <= 40:
    print(f"Você esta em Obesidade, procure um medico urgentemente!")
# – Acima de 40: Obesidade Mórbida
else:
    print(f"Você tem Obesidade Morbida, procure um medico imediatamente!")

