produto = input("Produto: ")
preço = float(input("Preço: ").replace(",", "."))
quantidade = int(input("Quantidade: "))
total = preço * quantidade
frete = total >= 100
print(f"{quantidade} x {produto} = R$ {total:.2f}")
print(f"Frete grátis? {frete}")