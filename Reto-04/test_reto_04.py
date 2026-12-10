"""Pruebas públicas del reto 04. No modifiques este archivo."""
from reto_04 import texto_a_numero

def test_caso_1():
    assert texto_a_numero('123') == 124

def test_caso_2():
    assert texto_a_numero('-45') == -44

def test_caso_3():
    assert texto_a_numero('0') == 1

def test_caso_4():
    assert texto_a_numero('007') == 8

def test_caso_5():
    assert texto_a_numero('-1') == 0
