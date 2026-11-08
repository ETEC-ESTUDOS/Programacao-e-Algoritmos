Algoritmo "ex06-t"
// Disciplina   : [Linguagem e Lógica de Programação]
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis
v,d,t: real


Inicio
// Seção de Comandos, procedimento, funções, operadores, etc...
escreva("Qual a distancia percorrida pelo projetil, em KM's: ")
leia(d)
escreva("Qual o tempo gasto pelo projetil até chegar no alvo, em minutos: ")
leia(t)

v <- (d*1000)/(t*60)

escreval("a velocidade deste projetil foi de: ",v)

Fimalgoritmo