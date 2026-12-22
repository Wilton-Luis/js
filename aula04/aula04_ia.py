negocio = input("Negócio: ")
s = int(input("Horas por semana respondendo Whatsapp: "))
v = float(input("Quanto vale uma hora de trabalho(R$): "))
a = int(input("% que a IA consegue reponder sozinha: "))
h = s * 4 * (a / 100)
e = h * v 
print(f"{negocio}: a IA libera {h} hrs por mês.")
print(f"Isso vale R${e:.2f} por mês e {e * 12:.2f} por ano.")
