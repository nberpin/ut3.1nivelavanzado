# 🐍 Curso Python: 5 retos de práctica

En este proyecto encontrarás cinco retos para practicar funciones, listas, cadenas, tipos de datos, operadores, condicionales y bucles.

Los ejercicios conservan la estructura y el nivel de la práctica anterior, pero incorporan una pequeña variación en cada enunciado. Lee con atención las condiciones nuevas: no todos los comportamientos son exactamente iguales a los de la versión anterior.

## Preparación

Necesitas Python, [uv](https://docs.astral.sh/uv/) y Visual Studio Code. Abre la carpeta principal del proyecto en VS Code.

Desde la terminal, prepara el entorno:

```bash
uv sync
```

## Estructura

Cada carpeta `Reto-XX` contiene:
- `reto_XX.py`: enunciado, ejemplos de entrada y salida en comentarios y función sin completar.
- `test_reto_XX.py`: pruebas automáticas. No modifiques este archivo.

## Resolver los retos

1. Lee el enunciado completo y fíjate en las condiciones añadidas.
2. Completa la función sustituyendo `pass`.
3. Respeta el nombre de la función y sus parámetros.
4. Guarda los cambios.
5. Ejecuta las pruebas con pytest.

## Ejecutar las pruebas

Para un reto concreto:

```bash
uv run pytest Reto-01 -v
```

Para todos los retos:

```bash
uv run pytest -v
```

## Índice

| Nº | Reto | Variación que debes tener en cuenta |
|---:|---|---|
| 1 | Interruptor de estados | Cambia tanto con `flick` como con `flip` |
| 2 | Suma de positivos | Solo suma los positivos que además sean pares |
| 3 | Eliminar caracteres | Elimina espacios y guiones bajos |
| 4 | Conversión a entero | Convierte el texto y devuelve el entero más uno |
| 5 | Par, impar o cero | El cero tiene su propia respuesta: `Zero` |

**Importante:** los tests son públicos y sirven para comprobar tu trabajo. No cambies los tests para adaptar el resultado a tu solución.
