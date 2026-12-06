def history(historial: list[str]):
    for i, c in enumerate(historial, start=1):
        print(f"{i} {c}")

def mkdir(carpetas:list[str], cuerpo: str):
    if cuerpo == "":
        print("mkdir <nome>")
    elif cuerpo not in carpetas:
        carpetas.append(cuerpo)
        print(f"Directorio {cuerpo} creado.")
    else:
        print(f"Erro: o directorio {cuerpo} xa existe")

def rm(carpetas:list[str], cuerpo: str):
    if cuerpo == "":
        print("rm <nome>")
    elif cuerpo in carpetas:
        carpetas.remove(cuerpo)
        print(f"Directorio {cuerpo} eliminado.")
    else:
        print(f"Erro: o directorio {cuerpo} non existe")

historial: list[str] = []
carpetas: list[str] = []

while True:
    entrada = input("admin@server:~$ ")
    partes = entrada.strip().split()
    comando =partes[0] if len(partes) > 0 else ""
    cuerpo = partes[1] if len(partes) > 1 else ""
    
    match comando:
        case "status":
            print("Sistema OK. CPU: 12%")
        case "reboot":
            print("Reiniciando servicios...")
        case "history":
            history(historial)
        case "mkdir":
            mkdir(carpetas, cuerpo)
        case "rm":
            rm(carpetas, cuerpo)
        case "ls":
            if len(carpetas) > 0:
                print(" ".join(carpetas))
            else:
                print("(baleiro)")
        case "exit":
            if "" in historial:
                historial.remove("")
            print(f"Pechando sesión... ({len(historial)} comandos)")
            break
        case _:
            print(f"Comando {comando} non recoñecido.")
        
    historial.append(entrada)

print("Pechando sesión...")

