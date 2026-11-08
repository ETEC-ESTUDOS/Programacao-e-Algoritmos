Algoritmo "ex06-d"
// Disciplina   : [Linguagem e Lógica de Programação] 
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis
t: inteiro
l,d,V: real

Inicio
// Seção de Comandos, procedimento, funções, operadores, etc...
escreva("qual foi a velocidade media na viagem? ")
leia(V)
escreva("Qual foi o tempo da viagem? ")
leia(t)

d <- t*V
l <- d/12

escreval("Será utilizado ",l,"L nesta viagem de", d,"Km em",t," horas com uma velocidade media de ", V,"Km/h")

Fimalgoritmo