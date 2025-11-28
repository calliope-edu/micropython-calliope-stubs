"""Generar números aleatorios."""
from typing import TypeVar, Sequence, Union, overload

def getrandbits(n: int) -> int:
    """Genera un número entero con ``n`` bits aleatorios.

Example: ``random.getrandbits(1)``

:param n: Un valor entre 1 y 30 (ambos inclusive)."""
    ...

def seed(n: int) -> None:
    """Inicializar el generador de números aleatorios.

Example: ``random.seed(0)``

:param n: La semilla entera

This will give you reproducibly deterministic randomness from a given starting
state (``n``)."""
    ...

def randint(a: int, b: int) -> int:
    """Elige un número entero aleatorio entre ``a`` y ``b`` inclusive.

Example: ``random.randint(0, 9)``

:param a: Valor inicial del rango (incluido)
:param b: Valor final del rango (incluido)

Alias for ``randrange(a, b + 1)``."""
    ...

@overload
def randrange(stop: int) -> int:
    """Elige un número entero seleccionado al azar entre cero y hasta (pero sin incluir)
``stop``.

Example: ``random.randrange(10)``

:param stop: Valor final del rango (excluido)"""
    ...

@overload
def randrange(start: int, stop: int, step: int=1) -> int:
    """Elige un elemento seleccionado aleatoriamente de ``range(start, stop, step)``.

Example: ``random.randrange(0, 10)``

:param start: El inicio del rango (incluido)
:param stop: El final del rango (exclusivo)
:param step: El paso."""
    ...
_T = TypeVar('_T')

def choice(seq: Sequence[_T]) -> _T:
    """Elige un elemento aleatorio de la secuencia no vacía ``seq``.

Example: ``random.choice([Image.HAPPY, Image.SAD])``

:param seq: Una secuencia.

If ``seq`` is  empty, raises ``IndexError``."""
    ...

def random() -> float:
    """Genera un número aleatorio de coma flotante en el rango [0,0; 1,0].

Example: ``random.random()``

:return: The random floating point number"""
    ...

def uniform(a: float, b: float) -> float:
    """Devuelve un número aleatorio de coma flotante entre ``a`` y ``b`` inclusive.

Example: ``random.uniform(0, 9)``

:param a: Valor inicial del rango (incluido)
:param b: Valor final del rango (incluido)"""
    ...