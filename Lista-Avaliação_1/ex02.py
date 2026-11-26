################################################################
# Descrição: Escrever um programa que calcule e apresente o    #
# somatório do número de grãos de trigo que se pode obter num  #
# tabuleiro de xadrez, obedecendo à seguinte regra: colocar um #
# grão de trigo no primeiro quadro e nos quadros seguintes o   #
# dobro do quadro anterior...                                  #
#                                                              #
# Parâmetros de entrada: Nenhum                                #
#                                                              #
# Valores de saída: O somatório total de grãos de trigo        #
#                                                              #
# Autor: Vinicius Duarte Cenzi Dias                            #
################################################################

total_graos = 1
for i in range(64):
    total_graos = total_graos*2

print(f"O total de grãos será de: {total_graos}")