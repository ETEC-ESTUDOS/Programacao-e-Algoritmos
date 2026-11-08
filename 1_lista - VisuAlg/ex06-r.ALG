Algoritmo "ex06-r"
// Disciplina   : [Linguagem e Lógica de Programação]
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis
a,b,c,n,w,t: inteiro

Inicio
// Seção de Comandos, procedimento, funções, operadores, etc...
escreva("Quantos votos o candidato A teve: ")
leia(a)
escreva("Quantos votos o candidato B teve: ")
leia(b)
escreva("Quantos votos o candidato C teve: ")
leia(c)
escreva("Quantos votos nulos teve: ")
leia(n)
escreva("Quantos votos em branco teve: ")
leia(w)

t <- a+b+c+n+b

escreval("O percentual correspondente do candidato A, considerando o total de votos é de: ",a/t*100:0:2,"%")
escreval("O percentual correspondente do candidato B, considerando o total de votos é de: ",b/t*100:0:2,"%")
escreval("O percentual correspondente do candidato C, considerando o total de votos é de: ",c/t*100:0:2,"%")
escreval("O percentual correspondente de votos nulos, considerando o total de votos é de: ",n/t*100:0:2,"%")
escreval("O percentual correspondente de votos em branco, considerando o total de votos é de: ",w/t*100:0:2,"%")

Fimalgoritmo