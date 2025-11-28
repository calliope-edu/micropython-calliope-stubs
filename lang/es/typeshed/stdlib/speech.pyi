"""Haz que el Calliope mini hable, cante y emita otros sonidos similares al habla."""
from typing import Optional
from .calliope import MicroBitDigitalPin, pin0

def translate(words: str) -> str:
    """Traduce palabras en inglés a fonemas.

Example: ``speech.translate('hello world')``

:param words: Una cadena de palabras en inglés.
:return: A string containing a best guess at the appropriate phonemes to pronounce.
The output is generated from this `text to phoneme translation table <https://github.com/s-macke/SAM/wiki/Text-to-phoneme-translation-table>`_.

This function should be used to generate a first approximation of phonemes
that can be further hand-edited to improve accuracy, inflection and
emphasis.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def pronounce(phonemes: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: Optional[MicroBitDigitalPin]=pin0) -> None:
    """Pronuncia los fonemas.

Example: ``speech.pronounce(' /HEHLOW WERLD')``

:param phonemes: La cadena de fonemas que se deben pronunciar.
:param pitch: Un número que representa el tono de la voz.
:param speed: Un número que representa la velocidad de la voz.
:param mouth: Un número que representa la boca de la voz.
:param throat: Un número que representa la garganta de la voz.
:param pin: Se puede utilizar un argumento opcional para especificar el pin de salida y anular el valor predeterminado ``pin0``.
Si no queremos que se reproduzca ningún sonido en los pines, podemos utilizar ``pin=None``. Solo Calliope mini V3.

Override the optional pitch, speed, mouth and throat settings to change the
timbre (quality) of the voice.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def say(words: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: MicroBitDigitalPin=pin0) -> None:
    """Di palabras en inglés.

Example: ``speech.say('hello world')``

:param words: La cadena de palabras que hay que decir.
:param pitch: Un número que representa el tono de la voz.
:param speed: Un número que representa la velocidad de la voz.
:param mouth: Un número que representa la boca de la voz.
:param throat: Un número que representa la garganta de la voz.
:param pin: Se puede utilizar un argumento opcional para especificar el pin de salida y anular el valor predeterminado ``pin0``.
Si no queremos que se reproduzca ningún sonido en los pines, podemos utilizar ``pin=None``. Solo Calliope mini V3.

The result is semi-accurate for English. Override the optional pitch, speed,
mouth and throat settings to change the timbre (quality) of the voice.

This is a short-hand equivalent of:
``speech.pronounce(speech.translate(words))``

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def sing(phonemes: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: MicroBitDigitalPin=pin0) -> None:
    """Canta fonemas.

Example: ``speech.sing(' /HEHLOW WERLD')``

:param phonemes: La cadena de palabras para cantar.
:param pitch: Un número que representa el tono de la voz.
:param speed: Un número que representa la velocidad de la voz.
:param mouth: Un número que representa la boca de la voz.
:param throat: Un número que representa la garganta de la voz.
:param pin: Se puede utilizar un argumento opcional para especificar el pin de salida y anular el valor predeterminado ``pin0``.
Si no queremos que se reproduzca ningún sonido en los pines, podemos utilizar ``pin=None``. Solo Calliope mini V3.

Override the optional pitch, speed, mouth and throat settings to change
the timbre (quality) of the voice.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...