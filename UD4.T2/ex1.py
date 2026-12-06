entrada = input("Contrasinal: ")

mayusculas = 0
minusculas = 0
numeros = 0
simbolos = 0
repeticion = "No"
puntuacion = 0
resultado = ""

for char in entrada:
    if entrada.count(char) >= 3:
        repeticion = "Si"

    if char.isdigit():
        numeros += 1
    elif char.isupper():
        mayusculas += 1
    elif char.islower():
        minusculas += 1
    else: 
        simbolos += 1

if len(entrada) >= 8: 
    puntuacion +=  1
if mayusculas > 0: 
    puntuacion += 1
if minusculas > 0: 
    puntuacion += 1
if numeros > 0: 
    puntuacion += 1
if simbolos > 0: 
    puntuacion += 1
if repeticion == "Si": 
    puntuacion -= 1

print(f"Maiúsculas: {mayusculas}")
print(f"Díxitos: {numeros}")
print(f"Símbolos: {simbolos}")
print(f"Puntuacion: {puntuacion}")