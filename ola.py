nome = input("Qual é o seu nome ?")
lugar = input("Onde você moras? ")
print(f"Nome:{nome}")
print(f"Cidade:{lugar}")
n = int(input("Número: "))
print(f"Dobro:{n * 2}")
print(f"Triplo:{n * 3}")
n1 = int(input("Nota 1: "))
n2 = int(input("Nota 2: "))
media = (n1 + n2) / 2
print(f"Media:{media}")
minutos = int(input("Minutos: "))
hrs = minutos // 60
min = minutos % 60
print(f"{hrs}hrs e {min}min")
total = float(input("Total da conta: "))
pessoas = int(input("Quantidade de pessoas: "))
preço = float( total / pessoas)
print(f"Cada um deve pagar: R${preço:.2f}")
valor = int(input("Valor do saque: "))
n1 = valor // 50
n2 = (valor % 50) // 20
n3 = ((valor % 50) % 20) // 10
n4 = (((valor % 50) % 20) % 10) // 1
print(f"Notas 50:{n1}")
print(f"Notas 20:{n2}")
print(f"Notas 10:{n3}")
print(f"Notas 1:{n4}")
while True:
    try:
        ano = int(input("Qual ano você nasceu?"))
        if ano<=2026 and ano>=1900:
            break
    except ValueError:
        print("Por favor, insira somente números.")
print(f"Ola {nome}!você tem {2026 - ano} anos.")
while True:
    try:
        a = input("escolha um número de 0 a 10-")
        x = int(a)
        if x<=10 and x>=0:
            break
        else:print("Por favor, insira somente números entre 0 e 10.")
    except ValueError:
        print("Por favor, insira somente números.")
while True:
    try:
        b = input("escolha um número de 0 a 10-")
        y = int(b)
        if y<=10 and y>=0:
            break
        else:print("Por favor, insira somente números entre 0 e 10.")
    except ValueError:
        print("Por favor, insira somente números.")
print(f"{a} + {b} = {x + y}")
