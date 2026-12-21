p = input("1° da fila: ")
s = input("2° da fila: ")
t = input("3° da fila: ")
print(f"Rodada 1: {p}, {s}, {t}")
p, s, t = s, t, p
print(f"Rodada 2: {p}, {s}, {t}")
p, s, t = s, t, p
print(f"Rodada 3: {p}, {s}, {t}")