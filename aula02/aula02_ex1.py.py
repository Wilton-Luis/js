while True:
    try:
        n1 = float(input("Nota1: ").replace(",", "."))
        break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

while True:
    try:
        n2 = float(input("Nota2: ").replace(",", "."))
        break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

while True:
    try:
        n3 = float(input("Nota3: ").replace(",", "."))
        break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")

m = (n1 + n2 + n3) / 3
print(f"Média: {m:.1f}")