################################################################
# Descrição: Elaborar um programa que leia sucessivamente      #
# valores numéricos e apresente no final o somatório, a média  #
# e o total de valores lidos. O programa deve ler os valores   #
# enquanto o usuário estiver fornecendo valores positivos. Ou  #
# seja, o programa deve parar quando o usuário fornece um      #
# valor negativo (menor que zero).                             #
#                                                              #
# Parâmetros de entrada: Valores numéricos positivos fornecidos #
#                         sucessivamente pelo usuário (encerra #
#                         ao digitar um número negativo).      #
#                                                              #
# Valores de saída: O somatório, a média aritmética e a        #
#                    quantidade total de valores positivos     #
#                    lidos.                                    #
#                                                              #
# Autor: Vinicius Duarte Cenzi Dias                            #
#                                                              #
################################################################
lista_valores = []
while True:
    num = int(input("Digite um Numero(Se negativo o Programa irá parar de receber valores): "))
    if num < 0:
        break
    else:
        lista_valores.append(num)
        
somatorio = 0
numeros_lidos = len(lista_valores)

for i in range(numeros_lidos):
    somatorio += lista_valores[i]

if numeros_lidos > 0:
    media = somatorio/numeros_lidos 

print(f"O somatorio de todos os valores lidos é de: {somatorio}")
print(f"A media de todos os valores lidos é de: {media}")
print(f"Foram {numeros_lidos} numeros lidos")