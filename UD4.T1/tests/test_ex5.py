import subprocess
import sys
import os

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex5.py")

def executar():
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
    )
    return resultado.stdout.strip()

def test_enunciado():
    esperado = (
        "Iniciando descarga...\n"
        "Descargando... 10%\n"
        "Descargando... 20%\n"
        "Descargando... 30%\n"
        "Descargando... 40%\n"
        "Descargando... 50%\n"
        "Descargando... 60%\n"
        "Descargando... 70%\n"
        "Descargando... 80%\n"
        "Descargando... 90%\n"
        "Descargando... 100%\n"
        "Descarga completada."
    )
    assert executar() == esperado