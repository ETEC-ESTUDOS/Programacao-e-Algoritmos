################################################################
# Descrição: Calcula o somatório dos valores pares na faixa de #
#   1 até 500.                                                 #
# Parâmetros de entrada: Não há.                               #
# Valores de saída: O valor do somatório dos números pares de  #
#   1 a 500.                                                   #
# Autor: Vincius Duarte                                        #
################################################################
soma = 0
for i in range(0,501,2):
    soma += i
print(f"A soma de todos os numeros pares entre 1 e 500 é de: {soma}")