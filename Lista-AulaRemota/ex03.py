################################################################
# Descrição: Verifica se a letra digitada é F ou M e informa o #
#   sexo.                                                      #
# Parâmetros de entrada: Uma letra digitada pelo usuário (F ou #
#   M).                                                        #
# Valores de saída: F - Feminino, M - Masculino ou Sexo        #
#   Inválido.                                                  #
# Autor: Vincius Duarte                                        #
################################################################
sx = input("Qual o seu sexo?: ")
if sx == "m" or sx == "M":
    print("Masculino")
elif sx == "f" or sx == "F":
    print("Feminino")
else:
    print("Sexo invalido, tente novamente")