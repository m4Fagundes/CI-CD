# Importa a função específica que queremos testar do arquivo main.py
from main import somar
import pytest

def test_soma_positiva():
    """
    Testa a soma de dois números positivos.
    """
    assert somar(5, 5) == 10

def test_soma_com_negativo():
    """
    Testa a soma com um número negativo.
    """
    assert somar(10, -2) == 8

def test_soma_com_zero():
    """
    Testa a soma com zero.
    """
    assert somar(7, 0) == 7

def test_soma_deve_falhar_com_string():
    """
    Testa se a função levanta um erro (TypeError) 
    quando uma string é passada.
    """
    with pytest.raises(TypeError):
        somar(10, "dois")

def test_soma_com_floats():
    """
    Testa a soma com números de ponto flutuante.
    """
    assert somar(2.5, 2.5) == 5.0