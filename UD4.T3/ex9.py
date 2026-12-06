orde = input("Introduce unha orde (FIN para parar): ")

while orde != "FIN":
    
    ordeLimpia = orde.strip().lower()

    # Me equivoque en el ejercicio y aqui puse orde en vez de ordeLimpia
    match ordeLimpia:
        case "start":
                print("Iniciando sistema...")
        case "stop":
                print("Detendo sistema...")
        case "axuda" | "help":
                print("Lista de comandos: start, stop, restart")
        case "restart":
                print("Reiniciando...")
        case _:
                print(f"Comando {ordeLimpia} non recoñecido")
   
    orde = input("Introduce unha orde (FIN para parar): ")
