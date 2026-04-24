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