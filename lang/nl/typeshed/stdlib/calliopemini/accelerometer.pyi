"""Meet de versnelling van de Calliope mini en herken gebaren."""
from typing import Tuple

def get_x() -> int:
    """Haal de versnellingsmeting op in de ``x``-as in milli-g. (haal x op)

Example: ``accelerometer.get_x()``

:return: A positive or negative integer depending on direction in the range +/- 2000mg."""
    ...

def get_y() -> int:
    """Haal de versnellingsmeting op in de ``y``-as in milli-g. (haal y op)

Example: ``accelerometer.get_y()``

:return: A positive or negative integer depending on direction in the range +/- 2000mg."""
    ...

def get_z() -> int:
    """Haal de versnellingsmeting op in de ``z``-as in milli-g. (haal z op)

Example: ``accelerometer.get_z()``

:return: A positive or negative integer depending on direction in the range +/- 2000mg."""
    ...

def get_values() -> Tuple[int, int, int]:
    """Haal de versnellingsmetingen in alle assen tegelijk op als een tuple. (haal waarden op)

Example: ``x, y, z = accelerometer.get_values()``

:return: a three-element tuple of integers ordered as X, Y, Z, each value a positive or negative integer depending on direction in the range +/- 2000mg"""
    ...

def get_strength() -> int:
    """Haal de versnellingsmeting van alle assen gecombineerd op, als een positief geheel getal. Dit is de stelling van Pythagoras som van de X-, Y- en Z-as. (haal sterkte op)

Example: ``accelerometer.get_strength()``

:return: The combined acceleration strength of all the axes, in milli-g."""
    ...

def current_gesture() -> str:
    """Haal de naam van het huidige gebaar op. (huidig gebaar)

Example: ``accelerometer.current_gesture()``

MicroPython understands the following gesture names: ``"up"``, ``"down"``,
``"left"``, ``"right"``, ``"face up"``, ``"face down"``, ``"freefall"``,
``"3g"``, ``"6g"``, ``"8g"``, ``"shake"``. Gestures are always
represented as strings.

:return: The current gesture"""
    ...

def is_gesture(name: str) -> bool:
    """Controleer of het genoemde gebaar momenteel actief is. (is gebaar)

Example: ``accelerometer.is_gesture('shake')``

MicroPython understands the following gesture names: ``"up"``, ``"down"``,
``"left"``, ``"right"``, ``"face up"``, ``"face down"``, ``"freefall"``,
``"3g"``, ``"6g"``, ``"8g"``, ``"shake"``. Gestures are always
represented as strings.

:param name: (naam) De naam van het gebaar.
:return: ``True`` if the gesture is active, ``False`` otherwise."""
    ...

def was_gesture(name: str) -> bool:
    """Controleer of het genoemde gebaar actief was sinds de laatste aanroep. (was gebaar)

Example: ``accelerometer.was_gesture('shake')``

MicroPython understands the following gesture names: ``"up"``, ``"down"``,
``"left"``, ``"right"``, ``"face up"``, ``"face down"``, ``"freefall"``,
``"3g"``, ``"6g"``, ``"8g"``, ``"shake"``. Gestures are always
represented as strings.

:param name: (naam) De naam van het gebaar.
:return: ``True`` if the gesture was active since the last call, ``False`` otherwise."""

def get_gestures() -> Tuple[str, ...]:
    """Geef een tuple terug met de gebarengeschiedenis. (haal gebaren op)

Example: ``accelerometer.get_gestures()``

Clears the gesture history before returning.

Gestures are not updated in the background so there needs to be constant
calls to some accelerometer method to do the gesture detection. Usually
gestures can be detected using a loop with a small :func:`calliope.sleep` delay.

:return: The history as a tuple, most recent last."""
    ...

def set_range(value: int) -> None:
    """Stel het gevoeligheidsbereik van de versnellingsmeter in, in g (standaard zwaartekracht), op de dichtstbijzijnde waarde die door de hardware wordt ondersteund, zodat het wordt afgerond naar ``2``, ``4`` of ``8`` g. (stel bereik in)

Example: ``accelerometer.set_range(8)``

:param value: (waarde) Nieuw bereik voor de versnellingsmeter, een geheel getal in ``g``."""