engenharia = 0
computacao = 0
administracao = 0
ageEngenharia = 0
ageComputacao = 0
ageAdministracao = 0
faixaEng = 0
faixaComp = 0
faixaAdm = 0


for i in range(1,501):
    print("1-engenharia;\n 2-computação;\n 3-administração")
    curso = int(input("Qual é o curso dele?: "))
    idade = int(input("Qual a idade dele?: "))
    if curso == 1:
        engenharia += 1
        ageEngenharia += idade
        if 20 <= idade <= 25:
            faixaEng += 1
    elif curso == 2:
        computacao += 1
        ageComputacao += idade
        if 20 <= idade <= 25:
            faixaComp += 1
    elif curso == 3:
        administracao += 1
        ageAdministracao += idade
        if 20 <= idade <= 25:
            faixaAdm += 1
    else:
        print("Curso Invalido! NÃO SERÁ CONTABILIZADO!")

mediaEng = ageEngenharia / engenharia if engenharia > 0 else 0
mediaComp = ageComputacao / computacao if computacao > 0 else 0
mediaAdm = ageAdministracao / administracao if administracao > 0 else 0

print(f"O curso de Engenharia, tem {engenharia} alunos, com media de idade de {mediaEng} anos, e tem {faixaEng} com idade entre 20 e 25 anos")
print(f"O curso de Computação, tem {computacao} alunos, com media de idade de {mediaComp} anos, e tem {faixaComp} com idade entre 20 e 25 anos")
print(f"O curso de Administração, tem {administracao} alunos, com media de idade de {mediaAdm} anos, e tem {faixaAdm} com idade entre 20 e 25 anos")

if mediaEng < mediaComp and mediaEng < mediaAdm:
    print("Engenharia é o curso com menor media de idade")
elif mediaComp < mediaEng and mediaComp < mediaAdm:
    print("Computação é o curso com menor media de idade")
elif mediaAdm < mediaComp and mediaAdm < mediaEng:
    print("Administração é o curso com menor media de idade")
else:
    if mediaEng == mediaAdm and mediaEng != mediaComp:
        print("Os cursos com menor media de idade é Engenharia e Administração")
    elif mediaEng == mediaComp and mediaEng != mediaAdm:
        print("Os cursos com menor media de idade é Engenharia e Computação")
    elif mediaAdm == mediaComp and mediaAdm != mediaEng:
        print("Os cursos com menor media de idade é Computação e Administração")
    else:
        print("Os cursos tem a mesma media de idade, ou seja, não tem menor ou maior media")
