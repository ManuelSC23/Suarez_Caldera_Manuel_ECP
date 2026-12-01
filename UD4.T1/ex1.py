entrada = input("Contrasinal: ")

mayusculas = 0
numeros = 0
simbolos = 0

for char in entrada:
    if char.isdigit():
        numeros = numeros + 1
    elif char.isupper():
        mayusculas = mayusculas + 1
    elif char.islower():
        continue
    else: 
        simbolos = simbolos + 1


print(f"Maiúsculas: {mayusculas}")
print(f"Díxitos: {numeros}")
print(f"Símbolos: {simbolos}")
