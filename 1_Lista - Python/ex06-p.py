'''Ler o valor correspondente ao salário mensal (variável SM) de um
trabalhador e também o valor do percentual de reajuste (variável PR)
a ser atribuído. Apresentar o valor do novo salário (variável NS)'''

sm = float(input("Qual o salario mensal?: "))
pr = float(input("Qual é o percentual de reajuste?: "))

ns = sm * (pr/100) + sm

print(f"O seu novo salario após o reajuste é de: {ns}")