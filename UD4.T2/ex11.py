# Puse el biblioteca: list[list[str | list[str]]] porque el ide no parava de avisarme del error: Error: Type of "biblioteca" is partially unknown Type of "biblioteca" is "list[list[Unknown]]"
biblioteca: list[list[str | list[str]]] = [
    ["George Orwell", ["1984", "Rebelión en la granja"]],
    ["Gabriel García Márquez", ["Cien años de soledad"]],
    ["Miguel de Cervantes", ["Don Quijote", "Novelas ejemplares"]],
    ["Fernando de Rojas", ["La Celestina"]],
]

lista_prosesada = [
    f"{libro} ({autor})" 
    for autor, libros in biblioteca
    for libro in libros
]

lista_prosesada.sort()
print(lista_prosesada)

# Fors para guiarme en el list comprehensions
#for autor, libros in biblioteca:
#    for libro in libros:
#        print(f"{libro} ({autor})")