import subprocess
import sys
import os
import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "ex2.py")
PROMPT = "Introduce un produto (FIN para rematar): "

def executar(linhas):
    """
    'linhas' é unha lista de strings que se envían ao script, unha por liña.
    Engádese 'FIN' automáticamente ao final para pechar a lectura.
    """
    entrada = "\n".join(linhas + ["FIN"]) + "\n"
    resultado = subprocess.run(
        [sys.executable, SCRIPT],
        input=entrada,
        capture_output=True,
        text=True,
    )
    # Limpiamos los prompts que el script imprime en stdout
    saida = resultado.stdout
    saida = saida.replace(PROMPT, "")
    return saida.strip()


# --- Caso do enunciado ---

def test_enunciado():
    esperado = (
        "Erro atopado na posición 1\n"
        "Erro atopado na posición 4\n"
        "Total erros: 2"
    )
    assert executar(["Teclado", "", "Rato", "Monitor", "", "Cable"]) == esperado

# --- Sen erros ---

def test_sin_erros():
    assert executar(["Teclado", "Rato", "Monitor"]) == "Total erros: 0"

# --- Un so erro ---

def test_un_erro():
    esperado = (
        "Erro atopado na posición 0\n"
        "Total erros: 1"
    )
    assert executar(["", "Teclado"]) == esperado

# --- Tres erros ---

def test_tres_erros():
    esperado = (
        "Erro atopado na posición 1\n"
        "Erro atopado na posición 3\n"
        "Erro atopado na posición 5\n"
        "Total erros: 3"
    )
    assert executar(["A", "", "B", "", "C", ""]) == esperado

# --- Error ao comezo ---

def test_erro_ao_principio():
    esperado = (
        "Erro atopado na posición 0\n"
        "Total erros: 1"
    )
    assert executar(["", "A", "B"]) == esperado

# --- Error ao final ---

def test_erro_ao_final():
    esperado = (
        "Erro atopado na posición 2\n"
        "Total erros: 1"
    )
    assert executar(["A", "B", ""]) == esperado

# --- Lista baleira (so FIN) ---

def test_lista_vacia():
    assert executar([]) == "Total erros: 0"

# --- Todos os elementos son erros ---

def test_todo_erros():
    esperado = (
        "Erro atopado na posición 0\n"
        "Erro atopado na posición 1\n"
        "Erro atopado na posición 2\n"
        "Total erros: 3"
    )
    assert executar(["", "", ""]) == esperado

# --- Tests parametrizados ---

@pytest.mark.parametrize("linhas, esperado", [
    (["Teclado", "", "Rato", "Monitor", "", "Cable"],
     "Erro atopado na posición 1\nErro atopado na posición 4\nTotal erros: 2"),
    (["Teclado", "Rato", "Monitor"], "Total erros: 0"),
    (["", "Teclado"], "Erro atopado na posición 0\nTotal erros: 1"),
    (["A", "", "B", "", "C", ""],
     "Erro atopado na posición 1\nErro atopado na posición 3\nErro atopado na posición 5\nTotal erros: 3"),
    ([], "Total erros: 0"),
])
def test_corrector_parametrizado(linhas, esperado):
    assert executar(linhas) == esperado