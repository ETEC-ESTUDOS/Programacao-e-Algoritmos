################################################################
# Descrição: Lê dois números e imprime o maior deles.          #
# Parâmetros de entrada: Dois números (inteiros ou decimais)   #
#   digitados pelo usuário.                                    #
# Valores de saída: O maior dos dois números (ou aviso de que  #
#   são iguais).                                               #
# Autor: Vincius Duarte                                        #
################################################################

n1 = float(input("Qual o primeiro numero?: "))
n2 = float(input("Qual o segundo numero?: "))

if n1 > n2:
    print(f"O numero {n1}, primeiro numero digitado, é maior que o {n2},segundo numero digitado")
elif n1 < n2:
    print(f"O numero {n1}, primeiro numero digitado, é menor que o {n2},segundo numero digitado")
else:
    print("Os numeros são iguais")