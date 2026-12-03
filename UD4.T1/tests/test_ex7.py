import subprocess
import sys
import os
import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex7.py")

def executar():
    """
    Executa o script e devolve a saída limpa (sen as liñas 'Intento N...').
    Coma o éxito é aleatorio, non se pasa entrada.
    """
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
    )
    saida = resultado.stdout
    # Eliminamos as liñas "Intento N..." para comparar so o relevante
    lineas = [l for l in saida.splitlines() if not l.startswith("Intento ")]
    return "\n".join(lineas).strip()

# --- Saídas posibles ---

EXITO = "Conectando ao servidor...\nConexión establecida."
FALLO = "Conectando ao servidor...\nErro crítico: Servidor inalcanzable tras 3 intentos."

# --- Test principal: a saída debe ser unha das dúas posibles ---

def test_saida_valida():
    salida = executar()
    assert salida in [EXITO, FALLO]

# --- Varias execucións para cubrir ambos casos ---

@pytest.mark.parametrize("ejecucion", range(10))
def test_salida_valida_multiples_ejecuciones(ejecucion):
    salida = executar()
    assert salida in [EXITO, FALLO]

# --- Test de estrutura: sempre comeza por "Conectando ao servidor..." ---

def test_estructura_inicio():
    salida = executar()
    assert salida.startswith("Conectando ao servidor...")

# --- Test de estrutura: sempre remata cunha das dúas frases ---

def test_estructura_fin():
    salida = executar()
    assert salida.endswith("Conexión establecida.") or salida.endswith(
        "Erro crítico: Servidor inalcanzable tras 3 intentos."
    )