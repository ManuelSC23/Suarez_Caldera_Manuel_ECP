ficheros_raw = ["  Data.csv ", "REPORTE.txt", "  foto.JPG", "Foto.jpg", "Informe Final.TXT", "notas"]

lista_prosesada: list[str] = []
lista_extension: list[str] = []
borrar: list[int] = []

for f in ficheros_raw:
    lista_prosesada.append(f.lower().strip().replace(" ", "_"))

for i, f in enumerate(lista_prosesada):
    if f in lista_prosesada[:i]:
        borrar.append(i)

borrar.reverse()

for i in borrar:
    del lista_prosesada[i]

for f in lista_prosesada:
    fichero = f.split(".")
    extension = fichero[1] if len(fichero) > 1 else ""
    lista_extension.append(extension)

print(f"Normalizados: {lista_prosesada}")

for i, e in enumerate(lista_extension):
    if e not in lista_extension[:i]:
        nombre = e if e != "" else "sen_extension"
        print(f"{nombre}: {lista_extension.count(e)}")
