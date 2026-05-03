# 1.Faça um programa que mostre a mensagem "Alo mundo" na tela:
# print("Alo mundo")

# 2.Faça um programa que peça dois números e imprima a soma:

# numero1 = float(input("Digite um numero: "))
# numero2 = float(input("Digite outro numero: "))
# print(f"A soma dos números é {numero1 + numero2}")

# 3. Faça um programa que peça as 4 notas bimestrais e mostre a média.

# n1 = float(input("Digite 1° nota: "))
# n2 = float(input("Digite 2° nota: "))
# n3 = float(input("Digite 3° nota: "))
# n4 = float(input("Digite 4° nota: "))

# resultado = (n1+n2+n3+n4) / 4

# print(f"A media entre as notas é {resultado:.2f}.")


'''notas = []    

while len(notas) < 4:
    try:
        numero = float(input(f"Digite o {len(notas) + 1}° número: "))
        if 0 <= numero <= 10:
            notas.append(numero)
        else: 
            print("valor não aceito")

    except ValueError:
        print("Apenas números são aceitos")

resultado = sum(notas)/ len(notas)
print(f"A media entre as notas é {resultado:.2f}.")'''

#4. Faça um programa que converta metros para centímetros:

# metros = float(input('Digite um valor en metros: '))

# print(f'O valor {metros}m convertido em centimentros é {metros*100}cm')

# 5. Faça um programa que peça o raio de um círculo, calcule e mostre sua área:

# from math import pi

# raio = float(input('Digite o raio de um círculo: '))

# area = pi * (raio**2) 

# print(f'A área do círculo de raio {raio:.2f} é {area:.2f}')

# 6.Faça um programa que calcule a área de um quadrado, em seguida mostre o dobro desta área para o usuário.

# lado = float(input('Digite o lado de um quadrado: '))

# area = lado**2

# print(f'A area de {lado} é {area} e o dobro é {area*2}')

# 6. Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

# valor = float(input('Digite quanto você ganha por hora: '))
# hora = float(input('Número de horas trabalhadas por dia: '))
# dias = int(input('Dias trabalhados no mês: '))

# salario = (valor*hora) * dias

# print(f'O salario após {dias} dias trabalhados é {salario:.2f}')



















