################################################################
# Descrição: Escrever um programa que possibilite calcular a   #
# área total em metros de uma residência com os cômodos sala,  #
# cozinha, banheiro, dois quartos, área de serviço, quintal,   #
# garagem, entre outros que podem ser fornecidos ao programa.  #
# O programa deve solicitar a entrada do nome, da largura e do #
# comprimento de um determinado cômodo. Em seguida, deve       #
# apresentar a área do cômodo lido e também uma mensagem       #
# solicitando ao usuário a confirmação de continuar calculando #
# novos cômodos. Caso o usuário responda "NÃO", o programa     #
# deve apresentar o valor total acumulado da área residencial. #
#                                                              #
# Parâmetros de entrada: Nome, largura e comprimento de cada   #
#                         cômodo, além da confirmação para     #
#                         continuar ou parar ("NÃO").          #
#                                                              #
# Valores de saída: A área individual de cada cômodo lido e,   #
#                    ao encerrar, o valor total acumulado da   #
#                    área residencial em metros quadrados.     #
#                                                              #
# Autor: Vinicius Duarte Cenzi Dias                            #
#                                                              #
################################################################
lista = []
areas = []
contador = 0
while True:
    linha = []
    nome = input("Qual o nome do comodo?: ")
    largura = float(input("Qual a largura do comodo?: "))
    comprimento = float(input("Qual é o comprimento do comodo?: "))
    linha.append(nome)
    linha.append(largura)
    linha.append(comprimento)
    lista.append(linha)
    r = input("Quer continuar a cadastrar[S/N]: ")
    contador += 1
    while r not in "SsNn":
        r = input("Quer continuar a cadastrar[S/N]: ")
    if r in "Nn":
        print("\n")
        print("-*-"*10)
        for linha in lista:
            print(linha)
            area = linha[1] * linha[2]
            areas.append(area)
        print("-*-"*10)
        break
for i in range(contador):
    print("\n")
    linha = lista[i]
    area = areas[i]
    print(f"A area do comodo {linha[0]} é de: {area}")