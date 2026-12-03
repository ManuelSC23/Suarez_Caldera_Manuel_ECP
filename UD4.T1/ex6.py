comando = input("admin@server:~$ ")

while comando != "exit":
    match comando:
        case "status":
            print("Sistema OK. CPU: 12%")
        case "reboot":
            print("Reiniciando servicios...")
        case _:
            print(f"Comando {comando} non recoñecido.")

    comando = input("admin@server:~$ ")

print("Pechando sesión...")