import subprocess
import sys
import os

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex10.py")

def executar():
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
    )
    return resultado.stdout.strip()

def test_enunciado():
    esperado = "['Privilexiado', 'Privilexiado', 'Usuario', 'Usuario', 'Privilexiado']"
    assert executar() == esperado