productos: list [str] = []
total = 0
entrada = input("Introduce un produto (FIN para rematar): ")

while entrada != "FIN":
    productos.append(entrada)
    entrada = input("")

for i, p in enumerate(productos):
    if p == "":
        print(f"Erro atopado na posición {i}")
        total = total+1

print(f"Total erros: {total}")