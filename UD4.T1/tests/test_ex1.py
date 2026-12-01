import subprocess
import sys
import os
import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex1.py")
PROMPT = "Contrasinal: "

def executar(entrada):
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        input=entrada + "\n",
        capture_output=True,
        text=True,
    )
    saida = resultado.stdout.strip()
    if saida.startswith(PROMPT):
        saida = saida[len(PROMPT):]
    return saida.strip()

# --- Casos do enunciado ---

def test_admin123():
    assert executar("Admin123") == "Maiúsculas: 1\nDíxitos: 3\nSímbolos: 0"

def test_secret_99():
    assert executar("#Secret_99") == "Maiúsculas: 1\nDíxitos: 2\nSímbolos: 2"

def test_ola():
    assert executar("ola") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 0"

# --- Casos con maiúsculas ---

def test_todo_maiusculas():
    assert executar("ABC") == "Maiúsculas: 3\nDíxitos: 0\nSímbolos: 0"

def test_todo_minusculas():
    assert executar("abc") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 0"

def test_mixto():
    assert executar("AbC") == "Maiúsculas: 2\nDíxitos: 0\nSímbolos: 0"

# --- Casos con díxitos ---

def test_todo_dixitos():
    assert executar("12345") == "Maiúsculas: 0\nDíxitos: 5\nSímbolos: 0"

def test_dixitos_con_letras():
    assert executar("a1b2c3") == "Maiúsculas: 0\nDíxitos: 3\nSímbolos: 0"

# --- Casos con símbolos ---

def test_todo_simbolos():
    assert executar("!@#$%") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 5"

def test_simbolos_con_letras():
    assert executar("a!b@c#") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 3"

# --- Casos con espazos ---

def test_con_espazos():
    assert executar("a b c") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 2"

# --- Casos mixtos ---

def test_mixto_completo():
    assert executar("Ab1!Cd2@") == "Maiúsculas: 2\nDíxitos: 2\nSímbolos: 2"

def test_so_un_caracter_mayuscula():
    assert executar("A") == "Maiúsculas: 1\nDíxitos: 0\nSímbolos: 0"

def test_so_un_caracter_digito():
    assert executar("7") == "Maiúsculas: 0\nDíxitos: 1\nSímbolos: 0"

def test_so_un_caracter_simbolo():
    assert executar("!") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 1"

# --- Cadena baleira ---

def test_cadena_baleira():
    assert executar("") == "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 0"

# --- Tests parametrizados (más compactos) ---

@pytest.mark.parametrize("entrada, esperado", [
    ("Admin123", "Maiúsculas: 1\nDíxitos: 3\nSímbolos: 0"),
    ("#Secret_99", "Maiúsculas: 1\nDíxitos: 2\nSímbolos: 2"),
    ("ola", "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 0"),
    ("ABC", "Maiúsculas: 3\nDíxitos: 0\nSímbolos: 0"),
    ("12345", "Maiúsculas: 0\nDíxitos: 5\nSímbolos: 0"),
    ("!@#$%", "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 5"),
    ("Ab1!Cd2@", "Maiúsculas: 2\nDíxitos: 2\nSímbolos: 2"),
    ("a b c", "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 2"),
    ("", "Maiúsculas: 0\nDíxitos: 0\nSímbolos: 0"),
])
def test_analizador_parametrizado(entrada, esperado):
    assert executar(entrada) == esperado