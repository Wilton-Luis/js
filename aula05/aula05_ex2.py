while True:
    try:
        compra = int(input("Valor da compra (R$): "))
        pago = int(input("Valor pago (R$): "))
        break
    except ValueError:
        print("Coloque números inteiros")
if pago < compra:
    print("Valor insuficiente")
else:
    troco = pago - compra
    print(f"Troco: R${troco}")
    n100 = troco // 100
    troco = troco % 100
    n50 = troco // 50
    troco = troco % 50
    n20 = troco // 20
    troco = troco % 20
    n10 = troco // 10
    troco = troco % 10
    n5 = troco // 5
    troco = troco % 5
    n2 = troco // 2
    n1 = troco % 1
    print(f"Notas de 100: {n100}", f"50: {n50}", f"20: {n20}", f"10: {n10}", f"5: {n5}", f"2: {n2}", sep=" | ")
    print(f"Moedas de 1: {n1}")