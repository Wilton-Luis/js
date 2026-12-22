cliente = input("Cliente: ")
p = int(input("Quantidade de pares: "))
u = float(input("Preço por par(R$): "))
s = p * u
desconto = float(input("Desconto(%): "))
d = s * (desconto / 100)
t = s - d
print("----Orçamento----")
print(f"Cliente: {cliente}")
print(f"Subtotal: R${s:.2f}")
print(f"Desconto ( {desconto}% ): R${d:.0f}")
print(f"Total: R${t:.2f}")
fechadas = p // 12
avulsas = p % 12
print(f"Caixas fechadas: {fechadas}  | Pares avulsos: {avulsas}")