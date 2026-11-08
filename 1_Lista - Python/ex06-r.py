'''Em uma eleição sindica concorreram ao cargo de presidente três
candidatos (A, B e C). Durante a apuração dos votos foram computados
votos nulos e votos em branco, além dos votos válidos para cada
candidato. Deve ser criado um programa de computador que faça a
leitura da quantidade de votos válidos para cada candidato, além de
efetuar também a leitura da quantidade de votos nulos e votos em
branco. Ao final o programa deve apresentar o número total de
eleitores, considerando votos vál idos, nu los e em branco; o percentual
correspondente de votos válidos em relação à quantidade de eleitores;
o percentual correspondente de votos válidos do candidato A em
relação à quantidade de eleitores; o percentual correspondente de
votos váli.dos do candidato B em relação à quantidade de eleitores; o
percentual correspondente de votos válidos do candidato C em rela-
ção à quantidade de eleitores; o percentual correspondente de votos
nulos em relação à quantidade de eleitores; e por último o percentual
correspondente de votos em branco em relação à quantidade de
eleitores.'''
a = int(input("Quantia de votos do candidato A: "))
b = int(input("Quantia de votos do candidato B: "))
c = int(input("Quantia de votos do candidato C: "))
nl = int(input("Quantia de votos nulos: "))
brnc = int(input("Quantia de votos em brancos: "))

total = a + b + c + nl + brnc

print(f"O total de votos foram {total}, o candidato A teve {((a/total)*100):.2f}% de votos, o candidato B teve {((b/total)*100):.2f}% de votos, o candidato C teve {((c/total)*100):.2f}% de votos, tendo {((nl/total)*100):.2f}% votos nulos e {((brnc/total)*100):.2f}%")
