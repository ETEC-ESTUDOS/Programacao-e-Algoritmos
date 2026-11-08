Algoritmo "ex06-f"
// Disciplina   : [Linguagem e Lógica de Programação]
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis
a,b,c: inteiro

Inicio
// Seção de Comandos, procedimento, funções, operadores, etc...
escreva("Qual o valor de A? ")
leia(a)
escreva("Qual o valor de B? ")
leia(b)

c <- b
b <- a
a <- c

escreval("O valor de A, agora, é de: ",a)
escreval("E o valor de B, agora, é de: ", b)

Fimalgoritmo