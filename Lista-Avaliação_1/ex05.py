################################################################
# Descrição: Elaborar um programa que apresente o resultado
# inteiro da divisão de dois números quaisquer, utilizando
# laços de repetição e sem utilizar o operador aritmético de
# divisão com quociente inteiro.
#
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente inteiro da divisão.
# Autor: Vinicius Duarte Cenzi Dias
################################################################
dividendo = float(input("Qual o dividendo da divisão?: "))
atual = dividendo
divisor = float(input("Qual vai ser o divisor da divisão?: "))
quociente = 0
while atual >= divisor:
    quociente += 1
    atual -= divisor

print(f"A parte inteira da divisão de {dividendo} por {divisor} é igual a {quociente}")