"""Pruebas públicas del reto 05. No modifiques este archivo."""
from reto_05 import par_o_impar

def test_caso_1():
    assert par_o_impar((4)) == 'Even'

def test_caso_2():
    assert par_o_impar((7)) == 'Odd'

def test_caso_3():
    assert par_o_impar((0)) == 'Zero'

def test_caso_4():
    assert par_o_impar((-3)) == 'Odd'

def test_caso_5():
    assert par_o_impar((-8)) == 'Even'
