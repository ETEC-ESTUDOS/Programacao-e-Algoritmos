################################################################
# Descrição: Calcula a soma dos cem primeiros números naturais #
#   (1 a 100).                                                 #
# Parâmetros de entrada: Não há.                               #
# Valores de saída: O valor da soma 1 + 2 + 3 + ... + 100.     #
# Autor: Vincius Duarte                                        #
################################################################
soma = 0
for i in range(1,101):
    soma += i
print(f"A soma de todos os primeiros 100 numeros da tabuada é de: {soma}")