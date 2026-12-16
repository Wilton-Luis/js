while True:
    try:
        M = int(input("Quantos minutos? "))
        break
    except ValueError:
        print("Entrada inválida, por favor digite somente números inteiros.")
h = M // 60
m = M % 60
print(f"{M} minutos valem a {h} hrs e {m} min.")