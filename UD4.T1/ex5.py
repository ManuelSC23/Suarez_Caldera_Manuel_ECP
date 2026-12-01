import time
import random

print("Iniciando descarga...")
progreso = 10
while progreso <= 100:
    time.sleep(random.random() * 0.12)
    print(f"Descargando... {progreso}%")

    progreso = progreso + 10

print("Descarga completada.")