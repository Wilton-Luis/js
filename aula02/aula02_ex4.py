while True:
    try:
        H = int(input("Hora da saída (0-23): "))
        if H <= 23 and H >= 0:
            break
        else:
            print("Entrada inválida, por favor digite um número entre 0 e 23.")
    except ValueError:
        print("Entrada inválida, por favor digite um número entre 0 e 23.")
while True:
    try:
        M = int(input("Minuto de saída :"))
        if M <= 59 and M >= 0:
            break
        else:
            print("Entrada inválida, por favor coloque-os minutos corretamente.")
    except ValueError:
        print("Entrada inválida, por favor digite um número")
while True:
    try:
        D = float(input("Distancia (km): ").replace(",", "."))
        if D > 0:
            break
        else:
            print("Entrada inválida, por favor digite uma distância válida.")
    except ValueError:
        print("Entrada inválida, por favor digite um número")
while True:
    try:
        V = float(input("Velocidade média (km/h): ").replace(",", "."))
        if V > 0:
            break
        else:
            print("Entrada inválida, por favor digite uma velocidade válida.")
    except ValueError:
        print("Entrada inválida, por favor digite um número")
T = D / V
t = round(T * 60)
horas = t // 60
minutos = t % 60
print(f"Tempo de viagem aproximadamente: {horas} hrs e {minutos:02d} minutos.")
chegada = H * 60 + M + t
chegada_h = (chegada // 60) % 24
chegada_m = chegada % 60
print(f"Horário de chegada aproximado: {chegada_h:02d}:{chegada_m:02d}")