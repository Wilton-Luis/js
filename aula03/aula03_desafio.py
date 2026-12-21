numero = input("Digite um número: ")
print(f"texto:   {numero}   ({type(numero)})")
numero1 = float(numero.replace(",", "."))
print(f"float:   {numero1:.2f}   ({type(numero1)})")
numero2 = int(numero1)
print(f"int:     {numero2}   ({type(numero2)})")
numero3 = numero1 >= 0
print(f"bool:    {numero3}   ({type(numero3)})")
