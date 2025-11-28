"""Wiskundige functies."""
from typing import Tuple

def acos(x: float) -> float:
    """De inverse cosinus berekenen.

Example: ``math.acos(1)``

:param x: Een getal
:return: The inverse cosine of ``x``"""
    ...

def asin(x: float) -> float:
    """De inverse sinus berekenen.

Example: ``math.asin(0)``

:param x: Een getal
:return: The inverse sine of ``x``"""
    ...

def atan(x: float) -> float:
    """De inverse tangens berekenen.

Example: ``math.atan(0)``

:param x: Een getal
:return: The inverse tangent of ``x``"""
    ...

def atan2(y: float, x: float) -> float:
    """De hoofdwaarde van de inverse tangens van ``y/x`` berekenen.

Example: ``math.atan2(0, -1)``

:param y: Een getal
:param x: Een getal
:return: The principal value of the inverse tangent of ``y/x``"""
    ...

def ceil(x: float) -> float:
    """Een getal naar positieve oneindigheid afronden.

Example: ``math.ceil(0.1)``

:param x: Een getal
:return: ``x`` rounded towards positive infinity."""
    ...

def copysign(x: float, y: float) -> float:
    """``x`` berekenen met het teken van ``y``.

Example: ``math.copysign(1, -1)``

:param x: Een getal
:param y: De bron van het teken voor de teruggegeven waarde
:return: ``x`` with the sign of ``y``"""
    ...

def cos(x: float) -> float:
    """De cosinus van ``x`` berekenen.

Example: ``math.cos(0)``

:param x: Een getal
:return: The cosine of ``x``"""
    ...

def degrees(x: float) -> float:
    """Radialen naar graden converteren.

Example: ``math.degrees(2 * math.pi)``

:param x: Een waarde in radialen
:return: The value converted to degrees"""
    ...

def exp(x: float) -> float:
    """De exponentiële waarde van ``x`` berekenen.

Example: ``math.exp(1)``

:param x: Een getal
:return: The exponential of ``x``."""
    ...

def fabs(x: float) -> float:
    """De absolute waarde van ``x`` teruggeven.

Example: ``math.fabs(-0.1)``

:param x: Een getal
:return: The absolute value of ``x``"""
    ...

def floor(x: float) -> int:
    """Een getal naar negatieve oneindigheid afronden.

Example: ``math.floor(0.9)``

:param x: Een getal
:return: ``x`` rounded towards negative infinity."""
    ...

def fmod(x: float, y: float) -> float:
    """De rest van ``x/y`` berekenen.

Example: ``math.fmod(10, 3)``

:param x: De teller
:param y: De noemer"""
    ...

def frexp(x: float) -> Tuple[float, int]:
    """Een drijvendekommagetal opsplitsen in mantisse en exponent.

Example: ``mantissa, exponent = math.frexp(2)``

The returned value is the tuple ``(m, e)`` such that ``x == m * 2**e``
exactly.  If ``x == 0`` then the function returns ``(0.0, 0)``, otherwise
the relation ``0.5 <= abs(m) < 1`` holds.

:param x: Een drijvendekommagetal
:return: A tuple of length two containing its mantissa then exponent"""
    ...

def isfinite(x: float) -> bool:
    """Controleren of een waarde eindig is.

Example: ``math.isfinite(float('inf'))``

:param x: Een getal.
:return: ``True`` if ``x`` is finite, ``False`` otherwise."""
    ...

def isinf(x: float) -> bool:
    """Controleren of een waarde oneindig is.

Example: ``math.isinf(float('-inf'))``

:param x: Een getal.
:return: ``True`` if ``x`` is infinite, ``False`` otherwise."""
    ...

def isnan(x: float) -> bool:
    """Controleren of een waarde geen getal (NaN) is.

Example: ``math.isnan(float('nan'))``

:param x: Een getal
:return: ``True`` if ``x`` is not-a-number (NaN), ``False`` otherwise."""
    ...

def ldexp(x: float, exp: int) -> float:
    """Bereken ``x * (2**exp)``.

Example: ``math.ldexp(0.5, 2)``

:param x: Een getal
:param exp: Gehele exponent
:return: ``x * (2**exp)``"""
    ...

def log(x: float, base: float=e) -> float:
    """Bereken de logaritme van ``x`` met de opgegeven basis (standaard de natuurlijke logaritme).

Example: ``math.log(math.e)``

With one argument, return the natural logarithm of x (to base e).

With two arguments, return the logarithm of x to the given base, calculated as ``log(x)/log(base)``.

:param x: Een getal
:param base: De te gebruiken basis
:return: The natural logarithm of ``x``"""
    ...

def modf(x: float) -> Tuple[float, float]:
    """Bereken het fractionele en het gehele deel van ``x``.

Example: ``fractional, integral = math.modf(1.5)``

:param x: Een getal
:return: A tuple of two floats representing the fractional then integral parts of ``x``.

Both the fractional and integral values have the same sign as ``x``."""
    ...

def pow(x: float, y: float) -> float:
    """Geeft ``x`` tot de macht ``y`` terug.

Example: ``math.pow(4, 0.5)``

:param x: Een getal
:param y: De exponent
:return: ``x`` to the power of ``y``"""
    ...

def radians(x: float) -> float:
    """Graden naar radialen converteren.

Example: ``math.radians(360)``

:param x: Een waarde in graden
:return: The value converted to radians"""
    ...

def sin(x: float) -> float:
    """De sinus van ``x`` berekenen.

Example: ``math.sin(math.pi/2)``

:param x: Een getal
:return: The sine of ``x``"""
    ...

def sqrt(x: float) -> float:
    """De vierkantswortel van ``x`` berekenen.

Example: ``math.sqrt(4)``

:param x: Een getal
:return: The square root of ``x``"""
    ...

def tan(x: float) -> float:
    """De tangens van ``x`` berekenen.

Example: ``math.tan(0)``

:param x: Een getal
:return: The tangent of ``x``."""
    ...

def trunc(x: float) -> int:
    """Een getal afronden naar 0.

Example: ``math.trunc(-0.9)``

:param x: Een getal
:return: ``x`` rounded towards zero."""
    ...
e: float
"""Grondtal van de natuurlijke logaritme"""
pi: float
"""De verhouding van de omtrek van een cirkel tot zijn diameter"""