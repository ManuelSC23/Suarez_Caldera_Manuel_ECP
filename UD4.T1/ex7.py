import random

conexion = False
intento = 0

print("Conectando ao servidor...")

while intento != 3:
    intento = intento + 1
    if random.random() > 0.7:
        conexion = True
        intento = 3
    else:
        print(f"Intento {intento}...")

if conexion:
    print("Conexión establecida.")
else:
    print("Erro crítico: Servidor inalcanzable tras 3 intentos.")
