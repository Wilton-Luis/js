while True:
    try:
        pares = int(input("Pares produzidos: "))
        break
    except ValueError:
        print("Coloque um número valido.")
while True:
    try:
        par_caixa = int(input("Pares por caixa: "))
        break
    except ValueError:
        print("Coloque um número valido")
caixa_cheia = pares // par_caixa
soltos = pares % par_caixa
print(f"Caixas cheias: {caixa_cheia}")
print(f"Pares soltos: {soltos}")