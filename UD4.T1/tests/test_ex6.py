import subprocess
import sys
import os
import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex6.py")
PROMPT = "admin@server:~$ "

def executar(comandos):
    """
    'comandos' é unha lista de strings que se envían ao script, unha por liña.
    Engádese 'exit' automáticamente ao final para pechar o bucle.
    """
    entrada = "\n".join(comandos + ["exit"]) + "\n"
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        input=entrada,
        capture_output=True,
        text=True,
    )
    # Limpamos os prompts que o script imprime en stdout
    saida = resultado.stdout.replace(PROMPT, "")
    return saida.strip()

# --- Caso do enunciado ---

def test_enunciado():
    esperado = (
        "Sistema OK. CPU: 12%\n"
        "Reiniciando servicios...\n"
        "Comando foo non recoñecido.\n"
        "Pechando sesión..."
    )
    assert executar(["status", "reboot", "foo"]) == esperado

# --- So status ---

def test_solo_status():
    esperado = (
        "Sistema OK. CPU: 12%\n"
        "Pechando sesión..."
    )
    assert executar(["status"]) == esperado

# --- So reboot ---

def test_solo_reboot():
    esperado = (
        "Reiniciando servicios...\n"
        "Pechando sesión..."
    )
    assert executar(["reboot"]) == esperado

# --- So un comando decoñecido ---

def test_comando_desconocido():
    esperado = (
        "Comando foo non recoñecido.\n"
        "Pechando sesión..."
    )
    assert executar(["foo"]) == esperado

# --- Varios comandos descoñecidos ---

def test_varios_desconocidos():
    esperado = (
        "Comando foo non recoñecido.\n"
        "Comando bar non recoñecido.\n"
        "Pechando sesión..."
    )
    assert executar(["foo", "bar"]) == esperado

# --- Sen comandos (so exit) ---

def test_sin_comandos():
    assert executar([]) == "Pechando sesión..."

# --- Mestura de comandos ---

def test_mezcla():
    esperado = (
        "Sistema OK. CPU: 12%\n"
        "Comando test non recoñecido.\n"
        "Reiniciando servicios...\n"
        "Sistema OK. CPU: 12%\n"
        "Pechando sesión..."
    )
    assert executar(["status", "test", "reboot", "status"]) == esperado

# --- Tests parametrizados ---

@pytest.mark.parametrize("comandos, esperado", [
    (["status", "reboot", "foo"],
     "Sistema OK. CPU: 12%\nReiniciando servicios...\nComando foo non recoñecido.\nPechando sesión..."),
    (["status"], "Sistema OK. CPU: 12%\nPechando sesión..."),
    (["reboot"], "Reiniciando servicios...\nPechando sesión..."),
    (["foo"], "Comando foo non recoñecido.\nPechando sesión..."),
    ([], "Pechando sesión..."),
])
def test_menu_parametrizado(comandos, esperado):
    assert executar(comandos) == esperado