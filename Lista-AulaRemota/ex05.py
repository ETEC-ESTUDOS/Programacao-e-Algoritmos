################################################################
# Descrição: Lê duas notas parciais, calcula a média e informa #
#   a situação do aluno.                                       #
# Parâmetros de entrada: Duas notas (de 0 a 10) digitadas pelo #
#   usuário.                                                   #
# Valores de saída: A média e a mensagem Aprovado, Reprovado   #
#   ou Aprovado com Distinção.                                 #
# Autor: Vincius Duarte                                        #
################################################################
n1 = float(input("Qual a primeira nota?: "))
n2 = float(input("Qual a segunda nota?: "))
media = (n1+n2)/2
if media == 10:
    print("Aprovado com distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")