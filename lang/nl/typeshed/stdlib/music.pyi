"""Melodieën maken en afspelen."""
from typing import Optional, Tuple, Union, List
from .calliope import MicroBitDigitalPin, pin0
DADADADUM: Tuple[str, ...]
"""Melodie: de opening van Beethovens 5e Symfonie in c mineur."""
ENTERTAINER: Tuple[str, ...]
"""Melodie: het openingsfragment van Scott Joplins ragtimeklassieker “The Entertainer”."""
PRELUDE: Tuple[str, ...]
"""Melodie: de opening van het eerste Prelude in C majeur uit J.S. Bachs 48 Preludes en Fuga’s."""
ODE: Tuple[str, ...]
"""Melodie: het “Ode an die Freude”-thema uit Beethovens 9e Symfonie in d mineur."""
NYAN: Tuple[str, ...]
"""Melodie: het Nyan Cat-thema (http://www.nyan.cat/).

The composer is unknown. This is fair use for educational porpoises (as they say in New York)."""
RINGTONE: Tuple[str, ...]
"""Melodie: iets dat klinkt als een mobiele telefoon\xadbeltoon.

To be used to indicate an incoming message.
"""
FUNK: Tuple[str, ...]
"""Melodie: een funky baslijn voor geheim agenten en criminele meesterbreinen."""
BLUES: Tuple[str, ...]
"""Melodie: een boogie-woogie 12-maten blues loopbas."""
BIRTHDAY: Tuple[str, ...]
"""Melodie: “Happy Birthday to You…”

For copyright status see: http://www.bbc.co.uk/news/world-us-canada-34332853
"""
WEDDING: Tuple[str, ...]
"""Melodie: de bruidsmars uit Wagners opera “Lohengrin”."""
FUNERAL: Tuple[str, ...]
"""Melodie: de “dodenmars”, ook bekend als Chopins Pianoconcert nr. 2 in b mineur, Op. 35."""
PUNCHLINE: Tuple[str, ...]
"""Melodie: een leuk fragment dat aangeeft dat er een grap is gemaakt."""
PYTHON: Tuple[str, ...]
"""Melodie: John Philip Sousa’s mars “Liberty Bell”, oftewel het thema van “Monty Python’s Flying Circus” (waarnaar de programmeertaal Python is vernoemd)."""
BADDY: Tuple[str, ...]
"""Melodie: de entree van een schurk uit het stomme\xadfilm\xadtijdperk."""
CHASE: Tuple[str, ...]
"""Melodie: een achtervolgingsscène uit het stomme\xadfilm\xadtijdperk."""
BA_DING: Tuple[str, ...]
"""Melodie: een kort signaal om aan te geven dat er iets is gebeurd."""
WAWAWAWAA: Tuple[str, ...]
"""Melodie: een heel verdrietige trombone."""
JUMP_UP: Tuple[str, ...]
"""Melodie: voor gebruik in een spel, geeft opwaartse beweging aan."""
JUMP_DOWN: Tuple[str, ...]
"""Melodie: voor gebruik in een spel, geeft neerwaartse beweging aan."""
POWER_UP: Tuple[str, ...]
"""Melodie: een fanfare om aan te geven dat een prestatie is behaald."""
POWER_DOWN: Tuple[str, ...]
"""Melodie: een droevige fanfare om aan te geven dat een prestatie verloren is gegaan."""

def set_tempo(ticks: int=4, bpm: int=120) -> None:
    """Het geschatte tempo voor afspelen instellen.

Example: ``music.set_tempo(bpm=120)``

:param ticks: Het aantal ticks dat een tel vormt.
:param bpm: Een geheel getal dat het aantal tellen per minuut bepaalt.

Suggested default values allow the following useful behaviour:

- music.set_tempo() – reset the tempo to default of ticks = 4, bpm = 120
- music.set_tempo(ticks=8) – change the “definition” of a beat
- music.set_tempo(bpm=180) – just change the tempo

To work out the length of a tick in milliseconds is very simple arithmetic:
60000/bpm/ticks_per_beat. For the default values that’s
60000/120/4 = 125 milliseconds or 1 beat = 500 milliseconds."""
    ...

def get_tempo() -> Tuple[int, int]:
    """Het huidige tempo ophalen als een tuple met gehele getallen: ``(ticks, bpm)``.

Example: ``ticks, beats = music.get_tempo()``

:return: The temp as a tuple with two integer values, the ticks then the beats per minute."""
    ...

def play(music: Union[str, List[str], Tuple[str, ...]], pin: Optional[MicroBitDigitalPin]=pin0, wait: bool=True, loop: bool=False) -> None:
    """Muziek afspelen.

Example: ``music.play(music.NYAN)``

:param music: muziek gespecificeerd in `een speciale notatie <https://calliope.cc/programmieren/editoren/python/python-api#musicalnotation>`_
:param pin: de uitgangspin voor gebruik met een externe luidspreker (standaard ``pin0``), ``None`` voor geen geluid.
:param wait: Als ``wait`` is ingesteld op ``True``, is deze functie blokkerend.
:param loop: Als ``loop`` is ingesteld op ``True``, wordt de melodie herhaald totdat ``stop`` wordt aangeroepen of de blokkerende aanroep wordt onderbroken.

Many built-in melodies are defined in this module."""
    ...

def pitch(frequency: int, duration: int=-1, pin: Optional[MicroBitDigitalPin]=pin0, wait: bool=True) -> None:
    """Een noot spelen.

Example: ``music.pitch(185, 1000)``

:param frequency: Een geheel getal voor de frequentie
:param duration: Een duur in milliseconden. Indien negatief, blijft het geluid doorgaan tot de volgende aanroep of een aanroep van ``stop``.
:param pin: Optionele uitgangspin (standaard ``pin0``).
:param wait: Als ``wait`` is ingesteld op ``True``, is deze functie blokkerend.

For example, if the frequency is set to 440 and the length to
1000 then we hear a standard concert A for one second.

You can only play one pitch on one pin at any one time."""
    ...

def stop(pin: Optional[MicroBitDigitalPin]=pin0) -> None:
    """Stopt alle muziekweergave op de ingebouwde luidspreker en op elke pin die geluid uitvoert.

Example: ``music.stop()``

:param pin: Een optioneel argument kan worden opgegeven om een pin te specificeren, bijvoorbeeld ``music.stop(pin1)``."""

def reset() -> None:
    """Zet ticks, bpm, duur en octaaf terug naar de standaardwaarden.

Example: ``music.reset()``

Values:
- ``ticks = 4``
- ``bpm = 120``
- ``duration = 4``
- ``octave = 4``"""
    ...