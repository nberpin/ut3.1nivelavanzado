"""Pruebas públicas del reto 02. No modifiques este archivo."""
from reto_02 import sumar_positivos

def test_caso_1():
    assert sumar_positivos([1, -4, 7, 0, 3, 8]) == 8

def test_caso_2():
    assert sumar_positivos([-2, -8, 0]) == 0

def test_caso_3():
    assert sumar_positivos([5, 6, 9, 10]) == 16

def test_caso_4():
    assert sumar_positivos([2, 4, 6]) == 12

def test_caso_5():
    assert sumar_positivos([]) == 0
