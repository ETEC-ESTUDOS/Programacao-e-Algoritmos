a = int(input("Qual é o valor da primeira reta? "))
b = int(input("Qual é o valor da segunda reta? "))
c = int(input("Qual é o valor da terceira reta? "))

if a + b <= c or a + c <= b or c + b <= a:
    print(f"NÃO FORMA UM TRIANGULO!")
elif a == b == c:
    print(f"VOCÊ TEM UM TRIANGULO EQUILATERO!")
elif a == b or a == c or c == b:
    print(f"VOCÊ TEM UM TRIANGULO ISOSCELES!")
else:
    print(f"VOCÊ TEM TRIANGULO ESCALENO!")
