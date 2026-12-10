"""Pruebas públicas del reto 03. No modifiques este archivo."""
from reto_03 import quitar_espacios

def test_caso_1():
    assert quitar_espacios('Hola mundo') == 'Holamundo'

def test_caso_2():
    assert quitar_espacios(' Python_es fácil ') == 'Pythonesfácil'

def test_caso_3():
    assert quitar_espacios('a _b_ c') == 'abc'

def test_caso_4():
    assert quitar_espacios('uno_dos tres') == 'unodostres'

def test_caso_5():
    assert quitar_espacios('') == ''
