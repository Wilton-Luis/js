nome = input("Nome do vendedor: ")
vendas = float(input("Total vendido no mês(R$): "))
comissao = vendas * 0.05
print(f"{nome} vendeu R${vendas:.2f} e receberá uma comissão de R${comissao:.2f}")