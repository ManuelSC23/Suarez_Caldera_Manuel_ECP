ventas = [
    [100, 200, 150], # Vendedor A
    [50,  50,  50], # Vendedor B
    [300, 100, 400] # Vendedor C
]

dias = len(ventas[0])
total_vendedores: list[int] = []
max_vendedores: list[int] = []
total_dia: list[int] = [0] * dias

mejor_dia = (0, 0)
mejor_vendedor = (0, 0)
total = 0

for indice_fila_vendedor, fila in enumerate(ventas):
     total_vendedor = 0
     max_vendedor = 0

     for indice_columna_dia, valor in enumerate(fila):
          total += valor 
          total_vendedor += valor
          total_dia[indice_columna_dia] += valor
          
          if valor > max_vendedor:
               max_vendedor = valor

     total_vendedores.append(total_vendedor)
     max_vendedores.append(max_vendedor)
     print(f"Vendedor {indice_fila_vendedor + 1}: {total_vendedor}")

for i, valor in enumerate(total_dia, start=1):
     if valor > mejor_dia[1]:
          mejor_dia = i, valor
     print(f"Día {i}: {valor}")

for i, valor in enumerate(total_vendedores, start=1):
     if valor > mejor_vendedor[1]:
          mejor_vendedor = i, valor
     

print(f"Mellor día: {mejor_dia[0]} ({mejor_dia[1]})")
print(f"Mellor vendedor: {mejor_vendedor[0]} ({mejor_vendedor[1]})")
print(f"Total: {total}")