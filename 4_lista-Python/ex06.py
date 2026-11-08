s = 0
for i in range(1,7):
    age = int(input(f"Qual a idade do {i}° Adolescente?: "))
    s += age

media = s/6

print(f"A media das idades destes adolecentes é de, aproximadamente: {media:.0f} anos")