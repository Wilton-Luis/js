a = input("Valor de a: ")
b = input("Valor de b: ")
print(f"Antes:  a = {a} | b = {b}")
a, b = b, a
print(f"Depois: a = {a} | b = {b}")