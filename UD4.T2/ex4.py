produtos = [
    ("Teclado", 45, "informática"),
    ("Monitor", 200, "informática"),
    ("Novela", 80, "libros"),
    ("Cadeira", 120, "mobles"),
    ("Dicionario", 30, "libros"),
]

prezos_finais: list[tuple[str, float]] = []
total = 0
for indice, p in enumerate(produtos):
    if p[1] > 60:
        if p[2] == "libros":
            producto = p[0], p[1]*4/100+p[1]
            prezos_finais.append(producto)
        else:
            producto = p[0], p[1]*21/100+p[1]
            prezos_finais.append(producto)

for _, p in prezos_finais:
    total += p

print(f"Prezos finais: {prezos_finais[0]}")
print(f"Total: {total:.2f}")