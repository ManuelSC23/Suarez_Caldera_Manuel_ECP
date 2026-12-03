logs = [
    "[INFO] Sistema iniciado",
    "[ERRO] Fallo de disco",
    "[WARNING] Memoria alta",
    "[ERRO] Conexión perdida"
]

logs_prosesados: list[str] = []

for log in logs:
    if "[ERRO]" in log:
        logs_prosesados.append(log.replace("[ERRO] ", ""))

print(logs_prosesados)
