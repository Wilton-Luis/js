pares = int(input("Pares do pedido: "))
while True:
    try:
        par_por_hora = int(input("Pares por hora da máquina: "))
        if par_por_hora > 0:
            break
        else:
            print("Coloque um valor válido maior do que zero")
    except ValueError:
        print("Coloque um valor válido")
Ho = int(input("Hora de inicio: "))
Mo = int(input("Minuto de inicio: "))
custo_por_par = float(input("Custo por par (R$): "))
Tm = (pares * 60 + (par_por_hora - 1)) // par_por_hora
hp = Tm // 60
mp = Tm % 60
Mt = Mo + mp
Hf = (hp + Ho + (Mt // 60)) % 24
Df = (hp + Ho + (Mt // 60)) // 24
Mf = Mt % 60
print(f"Tempo de produção: {hp}h{mp:02d}min")
print(f"Término: {Hf:02d}:{Mf:02d} (+{Df}dias)")
caixasc = pares // 12
caixasi = (pares % 12 + 11) //12
print(f"Caixas (12 pares): {caixasc + caixasi}")
custoT = custo_por_par * pares
print(f"Custo total: R${custoT:.2f}")