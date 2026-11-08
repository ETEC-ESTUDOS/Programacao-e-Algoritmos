numero = float(input("Qual o numero que você quer o dobro, triplo e a raiz quadrada?: "))

#Para conferir se o numero é inteiro ou decimal, para não ficar mostrando com ponto
if numero == round(numero):
    numero = int(numero)

#Mostrando os resultados
print(f"O dobro do numero {numero} é de: {numero*2}")
print(f"O triplo do numero {numero} é de: {numero*3}")
print(f"A raiz quadrada do numero {numero} é aproximadamente: {(numero**.5):.2f}")
