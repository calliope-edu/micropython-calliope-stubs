"""Genereer willekeurige getallen."""
from typing import TypeVar, Sequence, Union, overload

def getrandbits(n: int) -> int:
    """Genereert een geheel getal met ``n`` willekeurige bits.

Example: ``random.getrandbits(1)``

:param n: Een waarde tussen 1 en 30 (inclusief)."""
    ...

def seed(n: int) -> None:
    """Initialiseer de willekeurige getallengenerator.

Example: ``random.seed(0)``

:param n: Het gehele getal als zaad

This will give you reproducibly deterministic randomness from a given starting
state (``n``)."""
    ...

def randint(a: int, b: int) -> int:
    """Kies een willekeurig geheel getal tussen ``a`` en ``b`` (inclusief).

Example: ``random.randint(0, 9)``

:param a: Startwaarde van het bereik (inclusief)
:param b: Eindwaarde van het bereik (inclusief)

Alias for ``randrange(a, b + 1)``."""
    ...

@overload
def randrange(stop: int) -> int:
    """Kies een willekeurig geheel getal tussen nul en tot (maar niet inclusief) ``stop``.

Example: ``random.randrange(10)``

:param stop: Eindwaarde van het bereik (exclusief)"""
    ...

@overload
def randrange(start: int, stop: int, step: int=1) -> int:
    """Kies een willekeurig element uit ``range(start, stop, step)``.

Example: ``random.randrange(0, 10)``

:param start: Begin van het bereik (inclusief)
:param stop: Einde van het bereik (exclusief)
:param step: De stap."""
    ...
_T = TypeVar('_T')

def choice(seq: Sequence[_T]) -> _T:
    """Kies een willekeurig element uit de niet-lege sequentie ``seq``.

Example: ``random.choice([Image.HAPPY, Image.SAD])``

:param seq: Een sequentie.

If ``seq`` is  empty, raises ``IndexError``."""
    ...

def random() -> float:
    """Genereer een willekeurig drijvend-kommagetal in het bereik [0.0, 1.0].

Example: ``random.random()``

:return: The random floating point number"""
    ...

def uniform(a: float, b: float) -> float:
    """Retourneer een willekeurig drijvend-kommagetal tussen ``a`` en ``b`` (inclusief).

Example: ``random.uniform(0, 9)``

:param a: Startwaarde van het bereik (inclusief)
:param b: Eindwaarde van het bereik (inclusief)"""
    ...