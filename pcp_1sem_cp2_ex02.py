num1 = float(input("Qual o primeiro numero?"))
num2 = float(input("Qual o segundo numero?"))
num3 = float(input("Qual o terceiro numero?"))
a = 0
b = 0
c = 0

if num1 >= num2 and num1 >= num3:  # codigo para organização com objetivo do A ser o maior numero
    a = num1
    b = num2
    c = num3
    print(f"O lado A vai ser {num1}")
    print(f"O lado B vai ser {num2}")
    print(f"O lado C vai ser {num3}")
    print("situação 1")  # identificação para saber onde o codigo "entrou"

elif num2 >= num1 and num2 >= num3:
    a = num2
    b = num1
    c = num3
    print(f"O lado A vai ser {num2}")
    print(f"O lado B vai ser {num1}")
    print(f"O lado C vai ser {num3}")
    print("situação 2")  # identificação para saber onde o codigo "entrou"

elif num3 >= num1 and num3 >= num2:
    a = num3
    b = num1
    c = num2
    print(f"O lado A vai ser {num3}")
    print(f"O lado B vai ser {num1}")
    print(f"O lado C vai ser {num2}")
    print("situação 3")  # identificação para saber onde o codigo "entrou"

if a >= b + c:
    print("NÃO FORMA TRIANGULO")

elif (a * a) == (b * b) + (c * c):
    print("Triangulo Retangulo")

elif (a * a) > (b * b) + (c * c):
    print("Triangulo Obtusangulo")

elif (a * a) < (b * b) + (c * c):
    print("Triangulo Acutangulo")

if a == b == c:
    print("Triangulo Equilatero")

if a == b or a == c:
    print("Triangulo Isoceles")
'''Um triangulo pode ter mais de uma identificação, por exemplo: triangulo retangulo isoceles, assim o codigo
algumas vezes pode mostrar mais de um triangulo no final.'''


