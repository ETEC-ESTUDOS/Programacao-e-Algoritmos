Algoritmo "ex06-p"
// Disciplina   : [Linguagem e Lógica de Programação]
// Professor   : Antonio Carlos Nicolodi 
Var
// Seção de Declarações das variáveis 
sm,ns,pr:real

Inicio
// Seção de Comandos, procedimento, funções, operadores, etc... 
escreva("Qual o seu salario, antes do reajuste: R$")
leia(sm)
escreva("Qual o percentual de reajuste: ")
leia(pr)

ns <- sm *(pr/100) + sm

escreval("O seu salario apos o reajuste será de: R$",ns)

Fimalgoritmo