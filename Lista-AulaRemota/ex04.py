################################################################
# Descrição: Pergunta o turno de estudo e exibe a saudação     #
#   correspondente.                                            #
# Parâmetros de entrada: Uma letra digitada pelo usuário: M, V #
#   ou N.                                                      #
# Valores de saída: Bom Dia!, Boa Tarde!, Boa Noite! ou Valor  #
#   Inválido!.                                                 #
# Autor: Vincius Duarte                                        #
################################################################
print("Opções:\n M - Manhã\n V - Tarde\n N - Noite")
turno = input("Qual é o seu turno de estudo?: ")
if turno == "M" or turno == "m":
    print("Bom Dia!")
elif turno == "V" or turno == "v":
    print("Boa Tarde!")
elif turno == "N" or turno == "n":
    print("Boa Noite!")
else:
    print("Valor Invalido!")