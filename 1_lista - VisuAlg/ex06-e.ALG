Algoritmo "ex06-e"
// Disciplina   : [Linguagem e Lógica de Programação]
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis 
v,tx,p: real
t: inteiro

Inicio
// Seção de Comandos, procedimento, funções, operadores, etc... 
escreva("Qual o valor da prestacão? ")
leia(v)
escreva("Qual é o tempo da sua divida, com esta prestação? ")
leia(t)
escreva("Qual a taxa de acrescimo mensal desta sua divida? ")
leia(tx)

p <- v + (v* (tx/100) * t)

escreval("O valor da sua prestação com o acrescimo dos juros é de: R$",p)

Fimalgoritmo