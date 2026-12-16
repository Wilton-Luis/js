v = int(input("Qual o valor do saque? "))
n100 = v // 100
v = v % 100
n50 = v // 50
v = v % 50
n20 = v // 20
v = v % 20
n10 = v // 10
v = v % 10
n5 = v // 5
v = v % 5
n2 = v // 2
v = v % 2
n1 = v // 1
print(f"Notas de 100: {n100}")
print(f"Notas de 50: {n50}")
print(f"Notas de 20: {n20}")
print(f"Notas de 10: {n10}")
print(f"Notas de 5: {n5}")
print(f"Notas de 2: {n2}")
print(f"Notas de 1: {n1}")