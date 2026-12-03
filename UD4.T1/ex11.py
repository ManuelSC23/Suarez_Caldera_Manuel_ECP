libros = [
    ["1984", "Rebelión en la granja"], # George Orwell
    ["Cien años de soledad"], # García Márquez
    ["Don Quijote", "La Celestina"] # Cervantes
]

lista_prosesada = [l for libro in libros for l in libro] # Es bastante mas complicado de esta forma

lista_prosesada.sort()
print(lista_prosesada)


#libros = [
#    ["1984", "Rebelión en la granja"], # George Orwell
#    ["Cien años de soledad"], # García Márquez
#    ["Don Quijote", "La Galatea"] # Cervantes
#]


# Sin List Comprehension (para practicar)
#lista_prosesada: list[str] = []

#for libro in libros:
    #for l in libro:
        #lista_prosesada.append(l)

#lista_prosesada.sort()
#print(lista_prosesada)
