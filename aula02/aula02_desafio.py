numero = int(input("Digite um número inteiro com 3 dígitos: "))
centena = numero // 100
numero = numero % 100
dezena  = numero // 10
numero = numero % 10
unidade = numero
print(f"Centena: {centena}")
print(f"Dezena: {dezena}")
print(f"Unidade: {unidade}")
print(f"Invertido: {unidade}{dezena}{centena}")
print(f"Soma dos algarismos: {centena + dezena + unidade}")