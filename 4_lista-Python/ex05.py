s = 0
for i in range(1,6):
    nota = float(input(f"Qual a {i}° nota do aluno?: "))
    s += nota

media = s/5
print(f"A media das notas do aluno é de: {media:.2f}")