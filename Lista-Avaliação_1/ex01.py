################################################################
# Descrição: Elaborar um programa que apresente os resultados  #
# das potências do valor de base 3, elevado a um expoente que  #
# varie do valor 0 até o valor 15. O programa deve apresentar  #
# os valores 1, 3, 9, 27, ... 14348907. Sugestão: leve em      #
# consideração as definições matemáticas do cálculo de         #
# potência, em que qualquer valor numérico diferente de zero   #
# elevado a zero é 1, e todo valor numérico elevado a 1 é ele  #
# próprio. Não use em hipótese nenhuma o operador aritmético   #
# de exponenciação. Resolva o problema com a técnica de laço - #
# no braço.                                                    #
#                                                              #
# Parâmetros de entrada: Não há (os valores de base 3 e        #
#                         expoentes de 0 a 15 são fixos).      #
#                                                              #
# Valores de saída: Os resultados das potências de 3 elevado   #
#                    aos expoentes de 0 a 15 (1 até 14348907). #
#                                                              #
# Autor: Vinicius Duarte Cenzi Dias                            #
#                                                              #
###############################################################
potencia = 1
for i in range(16):
    if i == 0:
        potencia = 1
    else:
        potencia = potencia * 3
    print(potencia)