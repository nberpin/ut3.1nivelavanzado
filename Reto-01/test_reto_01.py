"""Pruebas públicas del reto 01. No modifiques este archivo."""
from reto_01 import flick_switch

def test_caso_1():
    assert flick_switch(['a', 'b', 'c']) == [True, True, True]

def test_caso_2():
    assert flick_switch(['a', 'flick', 'b', 'c']) == [True, False, False, False]

def test_caso_3():
    assert flick_switch(['flip', 'a', 'flick', 'b']) == [False, False, True, True]

def test_caso_4():
    assert flick_switch(['flick', 'flip', 'flick']) == [False, True, False]

def test_caso_5():
    assert flick_switch([]) == []
