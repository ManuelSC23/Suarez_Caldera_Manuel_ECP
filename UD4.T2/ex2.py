productos: list [str] = []
productos_limpio: list[str] = []
total = 0
entrada = input("Introduce un produto (FIN para rematar): ")

while entrada != "FIN":
    productos.append(entrada)
    entrada = input("")

for i, p in enumerate(productos):
    if p == "":
        print(f"Erro atopado na posición {i}: producto valeiro")
        total += 1
    elif p in productos[:i]:
        print(f"Erro atopado na posición {i}: duplicado de {p}")
        total += 1
    else:
        productos_limpio.append(p)

print(f"Total erros: {total}")
print(productos_limpio)