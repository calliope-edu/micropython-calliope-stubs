"""Laat de Calliope mini praten, zingen en andere spraakachtige geluiden maken."""
from typing import Optional
from .calliope import MicroBitDigitalPin, pin0

def translate(words: str) -> str:
    """Vertaal Engelse woorden naar fonemen.

Example: ``speech.translate('hello world')``

:param words: Een tekenreeks van Engelse woorden.
:return: A string containing a best guess at the appropriate phonemes to pronounce.
The output is generated from this `text to phoneme translation table <https://github.com/s-macke/SAM/wiki/Text-to-phoneme-translation-table>`_.

This function should be used to generate a first approximation of phonemes
that can be further hand-edited to improve accuracy, inflection and
emphasis.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def pronounce(phonemes: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: Optional[MicroBitDigitalPin]=pin0) -> None:
    """Spreek fonemen uit.

Example: ``speech.pronounce(' /HEHLOW WERLD')``

:param phonemes: De reeks fonemen die uitgesproken moeten worden
:param pitch: Een getal dat de toonhoogte van de stem vertegenwoordigt
:param speed: Een getal dat de snelheid van de stem vertegenwoordigt
:param mouth: Een getal dat de mond van de stem vertegenwoordigt
:param throat: Een getal dat de keel van de stem vertegenwoordigt
:param pin: Optioneel argument om de uitvoerpin op te geven, kan worden gebruikt om de standaardinstelling van ``pin0`` te overschrijven.
Als we geen geluid via de pinnen willen afspelen, kan ``pin=None`` gebruikt worden. Alleen Calliope mini V3.

Override the optional pitch, speed, mouth and throat settings to change the
timbre (quality) of the voice.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def say(words: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: MicroBitDigitalPin=pin0) -> None:
    """Zeg Engelse woorden.

Example: ``speech.say('hello world')``

:param words: De reeks woorden die moeten worden uitgesproken.
:param pitch: Een getal dat de toonhoogte van de stem vertegenwoordigt
:param speed: Een getal dat de snelheid van de stem vertegenwoordigt
:param mouth: Een getal dat de mond van de stem vertegenwoordigt
:param throat: Een getal dat de keel van de stem vertegenwoordigt
:param pin: Optioneel argument om de uitvoerpin op te geven, kan worden gebruikt om de standaardinstelling van ``pin0`` te overschrijven.
Als we geen geluid via de pinnen willen afspelen, kan ``pin=None`` gebruikt worden. Alleen Calliope mini V3.

The result is semi-accurate for English. Override the optional pitch, speed,
mouth and throat settings to change the timbre (quality) of the voice.

This is a short-hand equivalent of:
``speech.pronounce(speech.translate(words))``

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...

def sing(phonemes: str, pitch: int=64, speed: int=72, mouth: int=128, throat: int=128, pin: MicroBitDigitalPin=pin0) -> None:
    """Zing fonemen.

Example: ``speech.sing(' /HEHLOW WERLD')``

:param phonemes: De reeks woorden om te zingen.
:param pitch: Een getal dat de toonhoogte van de stem vertegenwoordigt
:param speed: Een getal dat de snelheid van de stem vertegenwoordigt
:param mouth: Een getal dat de mond van de stem vertegenwoordigt
:param throat: Een getal dat de keel van de stem vertegenwoordigt
:param pin: Optioneel argument om de uitvoerpin op te geven, kan worden gebruikt om de standaardinstelling van ``pin0`` te overschrijven.
Als we geen geluid via de pinnen willen afspelen, kan ``pin=None`` gebruikt worden. Alleen Calliope mini V3.

Override the optional pitch, speed, mouth and throat settings to change
the timbre (quality) of the voice.

See `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/speech.html>`_ for detailed information."""
    ...