################################################################
# Descrição: Mostra a tabuada de um número na forma            #
#   tradicional (de 1 a 10).                                   #
# Parâmetros de entrada: Um número inteiro digitado pelo       #
#   usuário.                                                   #
# Valores de saída: As 10 linhas da tabuada do número          #
#   informado.                                                 #
# Autor: Vincius Duarte                                        #
################################################################
num = int(input("Qual numero inteiro você quer a tabuada?: "))
for i in range(1,11):
    print(f"{num} x {i} = {num * i}")