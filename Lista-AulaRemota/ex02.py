################################################################
# Descrição: Lê um valor e informa se ele é positivo ou        #
#   negativo.                                                  #
# Parâmetros de entrada: Um número digitado pelo usuário.      #
# Valores de saída: Mensagem indicando se o valor é positivo,  #
#   negativo ou zero.                                          #
# Autor: Vincius Duarte                                        #
################################################################
num = float(input("Qual o numero que você quer que seja analisado?: "))
if num % 2 == 0:
    print(f"O numero {num} é PAR")
else:
    print(f"O numero {num} é IMPAR")