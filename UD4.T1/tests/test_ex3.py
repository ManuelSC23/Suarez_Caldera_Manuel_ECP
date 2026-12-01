import subprocess
import sys
import os

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex3.py")

def executar():
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
    )
    return resultado.stdout.strip()

def test_enunciado():
    esperado = (
        "Vendedor 1: 450\n"
        "Vendedor 2: 150\n"
        "Vendedor 3: 800"
    )
    assert executar() == esperado