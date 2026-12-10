"""
RETO 01: Interruptor de estados: flick y flip

Recibirás una lista de palabras. Debes devolver otra lista del mismo tamaño formada por valores booleanos (`True` o `False`).

El estado inicial es `True`. Cada vez que aparezca exactamente la palabra `"flick"` O la palabra `"flip"`, el estado cambia: si era `True`, pasa a `False`; si era `False`, pasa a `True`.

Después de comprobar si el elemento actual cambia el estado, añade el estado resultante a la lista de salida. Por tanto, la posición que contiene `"flick"` o `"flip"` ya refleja el nuevo estado.

Las demás palabras no cambian el estado. No elimines ni reordenes elementos.

Ejemplos de llamadas y resultados esperados:
# >>> flick_switch(['a', 'b', 'c'])
# [True, True, True]
# >>> flick_switch(['a', 'flick', 'b', 'c'])
# [True, False, False, False]
# >>> flick_switch(['flip', 'a', 'flick', 'b'])
# [False, False, True, True]
# >>> flick_switch(['flick', 'flip', 'flick'])
# [False, True, False]
"""

def flick_switch(elementos):
    """Implementa aquí la solución. No cambies el nombre ni los parámetros."""
    pass
