logs = [
    "[INFO] 08:15 Sistema iniciado",
    "[ERRO] 08:47 Fallo de disco",
    "[WARNING] 09:02 Memoria alta",
    "[ERRO] 09:30 Conexión perdida",
    "[erro] 10:05 Disco cheo",
    "[ERRO] 07:59 Erro de arranque",
]

entrada = input("Dende (HH:MM): ")

logs_prosesados = [ 
    f"{parte[1]} {parte[2]}" 
    for parte in (log.split(maxsplit=2) for log in logs)
    if parte[1] >= entrada and parte[0].lower() == "[erro]"
]

logs_prosesados.sort()

print(logs_prosesados)
print(f"Total: {len(logs_prosesados)} erros (de {len(logs)} lineas)")