portos = [80, 22, 8080, 3000, 443]

lista: list[str] = []

for p in portos:
    if p <= 1023:
        lista.append("Privilexiado")
    else:
        lista.append("Usuario")

print(lista)
