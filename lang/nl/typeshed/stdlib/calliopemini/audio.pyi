"""Speel geluiden af met de Calliope mini."""
from ..calliope import MicroBitDigitalPin, Sound, pin0
from typing import ClassVar, Iterable, Union

def play(source: Union[Iterable[AudioFrame], Sound, SoundEffect], wait: bool=True, pin: MicroBitDigitalPin=pin0, return_pin: Union[MicroBitDigitalPin, None]=None) -> None:
    """Speel een ingebouwd geluid, geluidseffect of aangepaste audioframes af. (afspelen)

Example: ``audio.play(Sound.GIGGLE)``

:param source: (bron) Een ingebouwde ``Sound`` zoals ``Sound.GIGGLE``, een ``SoundEffect`` of voorbeeldgegevens als een iterabele van ``AudioFrame``-objecten.
:param wait: (wachten) Als ``wait`` ``True`` is, blokkeert deze functie totdat het geluid is afgelopen.
:param pin: Een optioneel argument om de uitvoerpin te specificeren waarmee de standaard van ``pin0`` kan worden overschreven. Als we geen geluid willen afspelen, kunnen we ``pin=None`` gebruiken.
:param return_pin: (retourpin) Specificeert een differentiële randconnectorpin om aan te sluiten op een externe luidspreker in plaats van op aarde. Dit wordt genegeerd voor de **V3**-versie."""

def is_playing() -> bool:
    """Controleer of er een geluid wordt afgespeeld. (speelt af)

Example: ``audio.is_playing()``

:return: ``True`` if audio is playing, otherwise ``False``."""
    ...

def stop() -> None:
    """Stop alle audio-afspeelacties.

Example: ``audio.stop()``"""
    ...

class SoundEffect:
    """Een geluidseffect, samengesteld uit een set parameters die zijn geconfigureerd via de constructor of attributen. (geluidseffect)"""
    WAVEFORM_SINE: ClassVar[int]
    """Sinusgolfoptie gebruikt voor de parameter ``waveform``. (golfvorm sinus)"""
    WAVEFORM_SAWTOOTH: ClassVar[int]
    """Zaagtandgolfoptie gebruikt voor de parameter ``waveform``. (golfvorm zaagtand)"""
    WAVEFORM_TRIANGLE: ClassVar[int]
    """Driehoeksgolfoptie gebruikt voor de parameter ``waveform``. (golfvorm driehoek)"""
    WAVEFORM_SQUARE: ClassVar[int]
    """Vierkante golfoptie gebruikt voor de parameter ``waveform``. (golfvorm vierkant)"""
    WAVEFORM_NOISE: ClassVar[int]
    """Ruisoptie gebruikt voor de parameter ``waveform``. (golfvorm ruis)"""
    SHAPE_LINEAR: ClassVar[int]
    """Lineaire interpolatieoptie gebruikt voor de parameter ``shape``. (vorm lineair)"""
    SHAPE_CURVE: ClassVar[int]
    """Kromme-interpolatieoptie gebruikt voor de parameter ``shape``. (vorm kromme)"""
    SHAPE_LOG: ClassVar[int]
    """Logaritmische interpolatieoptie gebruikt voor de parameter ``shape``. (vorm log)"""
    FX_NONE: ClassVar[int]
    """Geen effect-optie gebruikt voor de parameter ``fx``. (fx geen)"""
    FX_TREMOLO: ClassVar[int]
    """Tremolo-effectoptie gebruikt voor de parameter ``fx``."""
    FX_VIBRATO: ClassVar[int]
    """Vibrato-effectoptie gebruikt voor de parameter ``fx``."""
    FX_WARBLE: ClassVar[int]
    """Triller-effectoptie gebruikt voor de parameter ``fx``. (fx triller)"""
    freq_start: int
    """Startfrequentie in Hertz (Hz), een getal tussen ``0`` en ``9999``"""
    freq_end: int
    """Eindfrequentie in Hertz (Hz), een getal tussen ``0`` en ``9999`` (freq einde)"""
    duration: int
    """Duur van het geluid in milliseconden, een getal tussen ``0`` en ``9999`` (duur)"""
    vol_start: int
    """Startvolume, een getal tussen ``0`` en ``255`` (volume start)"""
    vol_end: int
    """Eindvolume, een getal tussen ``0`` en ``255`` (volume einde)"""
    waveform: int
    """Type golfvorm, een van deze waarden: ``WAVEFORM_SINE``, ``WAVEFORM_SAWTOOTH``, ``WAVEFORM_TRIANGLE``, ``WAVEFORM_SQUARE``, ``WAVEFORM_NOISE`` (willekeurig gegenereerde ruis) (golfvorm)"""
    fx: int
    """Effect om aan het geluid toe te voegen, een van de volgende waarden: ``FX_TREMOLO``, ``FX_VIBRATO``, ``FX_WARBLE`` of ``FX_NONE``"""
    shape: int
    """Het type interpolatiecurve tussen de begin- en eindfrequenties, verschillende golfvormen hebben verschillende snelheden van frequentiewijziging. Een van de volgende waarden: ``SHAPE_LINEAR``, ``SHAPE_CURVE``, ``SHAPE_LOG`` (vorm)"""

    def __init__(self, freq_start: int=500, freq_end: int=2500, duration: int=500, vol_start: int=255, vol_end: int=0, waveform: int=WAVEFORM_SQUARE, fx: int=FX_NONE, shape: int=SHAPE_LOG):
        """Maak een nieuw geluidseffect aan.

Example: ``my_effect = SoundEffect(duration=1000)``

All the parameters are optional, with default values as shown above, and
they can all be modified via attributes of the same name. For example, we
can first create an effect ``my_effect = SoundEffect(duration=1000)``,
and then change its attributes ``my_effect.duration = 500``.

:param freq_start: Startfrequentie in Hertz (Hz), een getal tussen ``0`` en ``9999``.
:param freq_end: (freq einde) Eindfrequentie in Hertz (Hz), een getal tussen ``0`` en ``9999``.
:param duration: (duur) Duur van het geluid in milliseconden, een getal tussen ``0`` en ``9999``.
:param vol_start: (volume start) Startvolume, een getal tussen ``0`` en ``255``.
:param vol_end: (volume einde) Eindvolume, een getal tussen ``0`` en ``255``.
:param waveform: (golfvorm) Type golfvorm, een van deze waarden: ``WAVEFORM_SINE``, ``WAVEFORM_SAWTOOTH``, ``WAVEFORM_TRIANGLE``, ``WAVEFORM_SQUARE``, ``WAVEFORM_NOISE`` (willekeurig gegenereerde ruis).
:param fx: Effect om aan het geluid toe te voegen, een van de volgende waarden: ``FX_TREMOLO``, ``FX_VIBRATO``, ``FX_WARBLE`` of ``FX_NONE``.
:param shape: (vorm) Het type interpolatiecurve tussen de begin- en eindfrequenties, verschillende golfvormen hebben verschillende snelheden van frequentiewijziging. Een van de volgende waarden: ``SHAPE_LINEAR``, ``SHAPE_CURVE``, ``SHAPE_LOG``."""

    def copy(self) -> SoundEffect:
        """Maak een kopie van dit ``SoundEffect``. (kopiëren)

Example: ``sound_2 = sound_1.copy()``

:return: A copy of the SoundEffect."""

class AudioFrame:
    """Een ``AudioFrame``-object is een lijst van 32 samples, elk een unsigned byte
(geheel getal tussen 0 en 255).

It takes just over 4 ms to play a single frame.

Example::

    frame = AudioFrame()
    for i in range(len(frame)):
        frame[i] = 252 - i * 8"""

    def copyfrom(self, other: AudioFrame) -> None:
        """Overschrijf de gegevens in dit ``AudioFrame`` met de gegevens van een andere ``AudioFrame``-instantie. (kopiëren van)

Example: ``my_frame.copyfrom(source_frame)``

:param other: (ander) ``AudioFrame``-instantie waarvan de gegevens moeten worden gekopieerd."""

    def __len__(self) -> int:
        ...

    def __setitem__(self, key: int, value: int) -> None:
        ...

    def __getitem__(self, key: int) -> int:
        ...