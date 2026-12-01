ventas = [
    [100, 200, 150], # Vendedor A
    [50,  50,  50], # Vendedor B
    [300, 100, 400] # Vendedor C
]

v1 = 0
v2 = 0
v3 = 0

for indiceFila, fila in enumerate(ventas):
    for indiceColumna, valor  in enumerate(fila):
       match indiceFila:
           case 0:
                v1 = v1 + valor
           case 1:
                v2 = v2 + valor
           case _:
                v3 = v3 + valor

print(f"Vendedor 1: {v1}")
print(f"Vendedor 2: {v2}")
print(f"Vendedor 3: {v3}")