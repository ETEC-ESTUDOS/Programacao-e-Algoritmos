#Vinicius Duarte e Vitor Pontes

valorTotal = 0
processador = 0
memoria = 0
armazenamento = 0
placaVideo = 0

print("Bem vindo! Vamos montar seu PC...")

for i in range(0,10**100):
    print("codigo | Tipo \n 1     | Processador \n 2     | Memoria RAM \n 3     | Armazenamento \n 4     | Placa de Video \n 5     | Terminar configuração \n 6     | Sair")
    escolha = input("Qual é o codigo da peça que você quer escolher ? ")

    if escolha == "1" and processador == 0:
        for i in range(1,4):
            print("\n Escolha seu PROCESSADOR")
            print("codigo | Nome do processador | Preço \n 1     | Intel core i3 10100f | R$583 \n 2     | Intel core i5 12400f | R$809 \n 3     | Intel core i9 13900 | R$3979 \n 4     | AMD ryzen 3 5300g | R$818,50 \n 5     | AMD ryzen 5 8500g | R$1625 \n 6     | AMD ryzen 9 7900x | R$4055")
            escProcessador = input("Qual o codigo do processador que você quer para seu PC? ")
            if escProcessador == "1":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 583
                processador += 1
                break
            elif escProcessador == "2":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 809
                processador += 1
                break
            elif escProcessador == "3":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 3979
                processador += 1
                break
            elif escProcessador == "4":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 818.5
                processador += 1
                break
            elif escProcessador == "5":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 1625
                processador += 1
                break
            elif escProcessador == "6":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 4055
                processador += 1
                break
            elif i == 3:
                print("Você errou muitas vezes a entrada, tente novamente!")
            else:
                print("Entrada Invalida! Tente Novamente")
    elif escolha == "2" and memoria == 0:
        for i in range(1,4):
            print("\n Escolha sua MEMORIA RAM")
            print("codigo | Nome e Quantia de Armazenamento | preço \n 1     | XPG DDR5 lancer blade 8GB       | R$1369\n 2     | XPG DDR5 lancer blade 16GB      | R$2499\n 3     | XPG DDR5 lancer blade 32GB      | R$4894")
            escMemoria = input("Qual o codigo da memoria ram que você quer para seu PC? ")
            if escMemoria == "1":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 1369
                memoria += 1
                break
            elif escMemoria == "2":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 2499
                memoria += 1
                break
            elif escMemoria == "3":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 4894
                memoria += 1
                break
            elif i == 3:
                print("Você errou muitas vezes a entrada, tente novamente!")
            else:
                print("Entrada Invalida! Tente novamente!")
    elif escolha == "3" and armazenamento == 0:
        for i in range(1,4):
            print("\n Escolha seu ARMAZENAMENTO")
            print("codigo | Tipo de Armazenamento \n 1     | HDD \n 2     | SSD")
            escTypeArm = input("Qual o code do tipo de armazenamento que você  quer para seu PC? ")
            if escTypeArm == "1":

                print("codigo | Nome e Quantia de Armazenamento  | preço\n 1     | Patriot Burst Elite 120GB | R$399.99 \n 2     | Kingston MV3 500GB NVME | R$823,50 \n 3     | Kingston MV3 1TB NVME | R$1270,41")
                escArmazenamento = input("Qual o codigo do SSD que você quer para seu PC? ")
                if escArmazenamento == "1":
                    print("Otima escolha! Vamos continuar...")
                    valorTotal += 399.99
                    armazenamento += 1
                    break
                elif escArmazenamento == "2":
                    print("Otima escolha! Vamos continuar...")
                    valorTotal += 823.5
                    armazenamento += 1
                    break
                elif escArmazenamento == "3":
                    print("Otima escolha! Vamos continuar...")
                    valorTotal += 1270.41
                    armazenamento += 1
                    break
                elif i == 3:
                    print("Você deu muitas entradas invalidas, tente novamente!")
                else:
                    print("Entrada Invalida! Tente Novamente")

            elif escTypeArm == "2":

                print("codigo | Tipo de Armazenamento | preço \n 1     | WD Purple SATA 64Mb 500GB | R$137.45 \n 2     | Seagate ST1000 VM002 2.0 1TB | R$ 239")
                escArmazenamento = input("Qual o codigo do HDD que você quer para seu PC? ")
                if escArmazenamento == "1":
                    print("Otima escolha! Vamos continuar...")
                    valorTotal += 137.45
                    armazenamento += 1
                    break
                elif escArmazenamento == "2":
                    print("Otima escolha! Vamos continuar...")
                    valorTotal += 239
                    armazenamento += 1
                    break
                elif i == 3:
                    print("Você errou muitas entradas, tente novamente!")
                else:
                    print("Entrada Invalida! Preste mais atenção da proxima vez")
            elif i == 3:
                print("Você deu muitas entradas erradas, tente novamente")
            else:
                print("Entrada Invalida! Preste mais atenção da proxima vez")
    elif escolha == "4" and placaVideo == 0:
        for i in range(1,4):
            print("\n Escolha sua PLACA DE VIDEO")
            print("codigo | Nome da placa de video | preço \n 1     | NVIDIA GeFORCE RTX2060 | R$1099\n 2     | AMD Radeon RX7600 | R$1699 \n 3     | NVIDIA GeFORCE RTX5070 | R$4599")
            escPlaca = input("Qual o codigo da placa de video que você quer para seu PC? ")
            if escPlaca == "1":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 1099
                placaVideo += 1
                break
            elif escPlaca == "2":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 1699
                placaVideo += 1
                break
            elif escPlaca == "3":
                print("Otima escolha! Vamos continuar...")
                valorTotal += 4599
                placaVideo += 1
                break
            elif i == 3:
                print("Você deu muitas entradas invalidas, tente novamente!")

    elif escolha == "5" and processador == 1 and memoria == 1 and armazenamento == 1 and placaVideo == 1:
        for i in range(1,10**100):
            print(f"Montagem do PC finalizada!")
            if valorTotal <= 3386.49:
                print("O seu PC esta com uma Configuração Basica")
            elif valorTotal <= 4949.19:
                print("O seu PC esta com uma Configuração Intermediaria")
            else:
                print("O seu PC esta com uma Configuração Avançada Tecnicamente")
            print(f"Preço Final: {valorTotal}")
            print("Obrigado por comprar com a gente, que tal comprar alguns acessorios para seu novissímo PC(se ja comprou, assinale N)? ")
            escAcessorios = input("[S/N] ").upper()
            if escAcessorios == "S":
                print("Codigo | Tipo \n 1     | Entrada \n 2     | Saida")
                escTipo = input("Qual o codigo? ")
                if escTipo == "1":
                    print("codigo | Tipo de Entrada | preço \n 1     | Combo RedDragon Ultimate Gaming RIG/RGB | R$450 \n 2     | Combo Teclado e Mouse DrOffice | R$39.99")
                    escEntrada = input("Qual o codigo? ")
                    if escEntrada == "1":
                        valorTotal += 450
                    elif escEntrada == "2":
                        valorTotal += 39.99
                    else:
                        print("Entrada Invalida!")
                elif escTipo == "2":
                    print("codigo | Nome do processador | Preço \n 1     | Monitor LG Ultra Gear OLED | R$5600 \n 2     | Monitor DrOffice | R$490 \n 3     | Caixa de Som Edífier MR4 | R$990 \n 4     |  Headset Gamer Logitech GPro X | R$890 ")
                    escSaida = input("Qual o codigo? ")
                    if escSaida == "1":
                        valorTotal += 5600
                    elif escSaida == "2":
                        valorTotal += 490
                    elif escSaida == '3':
                        valorTotal += 990
                    elif escSaida == "4":
                        valorTotal += 890
                    else:
                        print("Entrada Invalida!")
                else:
                    print("Entrada Invalida! Tente Novamente!")
            elif escAcessorios == "N":
                print(f"Formas de pagamento:\n1- A vista c/ 10% de desconto: {valorTotal * 0.9}\n2- 3x Sem juros de: {valorTotal / 3}")
                escPag = input("Qual o codigo do metodo de pagamento? ")
                if escPag == "1":
                    print(f"Obrigado por comprar com a gente, você irá pagar agora: {valorTotal * 0.9}")
                    processador,armazenamento,memoria,placaVideo = 0
                    break
                elif escPag == "2":
                    print(f"Obrigado por comprar com a gente, você irá pagar agora: {valorTotal / 3}")
                    processador, armazenamento, memoria, placaVideo = 0
                    break
                else:
                    print("Metodo Invalida!")
            else:
                print("Entrada Invalida!")
    elif escolha == "6":
        break
    else:
        print("Entrada Invalida! Se já escolheu todas as peças escolha terminar configuração!")