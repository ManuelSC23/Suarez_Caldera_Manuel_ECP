ficheros_raw = ["  Data.csv ", "REPORTE.txt", "  foto.JPG"]

lista_prosesada: list[str] = []

for f in ficheros_raw:
    lista_prosesada.append(f.lower().replace(" ", ""))
    
print(lista_prosesada)

# List Comprehension es menos recomendable para mi ya que estoy acostumbrado a iterar listas usando bucles for.

#ficheros_raw = ["  Data.csv ", "REPORTE.txt", "  foto.JPG"]
#lista_prosesada = [f.lower().replace(" ", "") for f in ficheros_raw]
#print(lista_prosesada)
