prezos_brutos = [100, 50, 12, 200, 500]

prezos_finais: list[float] = []

for indice, p in enumerate(prezos_brutos):
    if p > 60:
        prezos_finais.append(p*10/100+p)

print(f"Prezos finais: {prezos_finais}")