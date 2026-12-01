import subprocess
import sys
import os

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex11.py")

def executar():
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
    )
    return resultado.stdout.strip()

def test_enunciado():
    # Lista aplanada e ordenada alfabéticamente
    esperado = "['1984', 'Cien años de soledad', 'Don Quijote', 'La Celestina', 'Rebelión en la granja']"
    assert executar() == esperado