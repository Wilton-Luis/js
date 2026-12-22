cliente = input("Cliente: ")
pares = int(input("Pares: "))
preço = float(input("Preço do par($): "))
parcelas = int(input("Parcelas: "))
produtos = preço * pares
bool = produtos >= 500
frete = 35 * (not bool)
total = produtos + frete
centavos = round(total * 100)
p = centavos // parcelas
resto = centavos % parcelas
print("=" * 32)
print("RECIBO", cliente, sep=" - ")
print("=" * 32)
print(f"Produtos: R${produtos}")
print(f"Frete grátis? {bool}", f"Frete: R${frete}", sep=" | ")
print(f"TOTAL:R${total}")
resto = centavos % parcelas
if resto == 0:
    print(f"{parcelas}x de R$ {p / 100:.2f}")
else:
    print(f"{parcelas - 1}x de R$ {p / 100:.2f} + 1x de R$ {(p + resto) / 100:.2f}")