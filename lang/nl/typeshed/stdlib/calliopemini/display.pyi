"""Toon tekst, afbeeldingen en animaties op het 5×5 LED-scherm."""
from ..calliope import Image
from typing import Union, overload, Iterable

def get_pixel(x: int, y: int) -> int:
    """Verkrijg de helderheid van de LED op kolom ``x`` en rij ``y``. (verkrijg pixel)

Example: ``display.get_pixel(0, 0)``

:param x: De displaykolom (0..4)
:param y: De displayrij (0..4)
:return: A number between 0 (off) and 9 (bright)"""
    ...

def set_pixel(x: int, y: int, value: int) -> None:
    """Stel de helderheid van de LED op kolom ``x`` en rij ``y`` in. (stel pixel in)

Example: ``display.set_pixel(0, 0, 9)``

:param x: De displaykolom (0..4)
:param y: De displayrij (0..4)
:param value: (waarde) De helderheid tussen 0 (uit) en 9 (fel)"""
    ...

def clear() -> None:
    """Stel de helderheid van alle LEDs in op 0 (uit). (wissen)

Example: ``display.clear()``"""
    ...

def show(image: Union[str, float, int, Image, Iterable[Image]], delay: int=400, wait: bool=True, loop: bool=False, clear: bool=False) -> None:
    """Toont afbeeldingen, letters of cijfers op het LED-scherm. (weergeven)

Example: ``display.show(Image.HEART)``

When ``image`` is an image or a list of images then each image is displayed in turn.
If ``image`` is a string or number, each letter or digit is displayed in turn.

:param image: (afbeelding) Een string, getal, afbeelding of lijst met afbeeldingen om te tonen.
:param delay: (vertraging) Elke letter, cijfer of afbeelding wordt getoond met ``delay`` milliseconden ertussen.
:param wait: (wachten) Als ``wait`` ``True`` is, blokkeert deze functie tot de animatie klaar is, anders loopt de animatie op de achtergrond.
:param loop: (herhalen) Als ``loop`` ``True`` is, zal de animatie voor altijd herhalen.
:param clear: (wissen) Als ``clear`` ``True`` is, wordt het scherm gewist nadat de reeks is beëindigd.

The ``wait``, ``loop`` and ``clear`` arguments must be specified using their keyword."""
    ...

def scroll(text: Union[str, float, int], delay: int=150, wait: bool=True, loop: bool=False, monospace: bool=False) -> None:
    """Scrolt een getal of tekst op het LED-scherm. (scrollen)

Example: ``display.scroll('Calliope mini')``

:param text: (tekst) De string om te scrollen. Als ``text`` een geheel getal of float is, wordt het eerst omgezet naar een string met ``str()``.
:param delay: (vertraging) De parameter ``delay`` bepaalt hoe snel de tekst scrolt.
:param wait: (wachten) Als ``wait`` ``True`` is, blokkeert deze functie tot de animatie klaar is, anders loopt de animatie op de achtergrond.
:param loop: (herhalen) Als ``loop`` ``True`` is, zal de animatie voor altijd herhalen.
:param monospace: Als ``monospace`` ``True`` is, nemen alle tekens 5 pixelkolommen in breedte in, anders is er precies 1 lege pixelkolom tussen elk teken tijdens het scrollen.

The ``wait``, ``loop`` and ``monospace`` arguments must be specified
using their keyword."""
    ...

def on() -> None:
    """Zet het LED-scherm aan. (aan)

Example: ``display.on()``"""
    ...

def off() -> None:
    """Zet het LED-scherm uit (uitschakelen maakt het mogelijk de GPIO-pinnen voor andere doeleinden te gebruiken). (uit)

Example: ``display.off()``"""
    ...

def is_on() -> bool:
    """Controleer of het LED-scherm is ingeschakeld. (is aan)

Example: ``display.is_on()``

:return: ``True`` if the display is on, otherwise returns ``False``."""
    ...

def read_light_level() -> int:
    """Lees het lichtniveau. (lees lichtniveau)

Example: ``display.read_light_level()``

Uses the display's LEDs in reverse-bias mode to sense the amount of light
falling on the display.

:return: An integer between 0 and 255 representing the light level, with larger meaning more light."""
    ...