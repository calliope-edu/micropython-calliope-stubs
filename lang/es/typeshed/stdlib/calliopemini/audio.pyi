"""Reproduce sonidos utilizando Calliope mini (importa ``audio`` para compatibilidad con V1 y V2)."""
from ..calliope import MicroBitDigitalPin, Sound, pin0
from typing import ClassVar, Iterable, Union

def play(source: Union[Iterable[AudioFrame], Sound, SoundEffect], wait: bool=True, pin: MicroBitDigitalPin=pin0, return_pin: Union[MicroBitDigitalPin, None]=None) -> None:
    """Reproduce un sonido integrado, un efecto de sonido o fotogramas de audio personalizados.

Example: ``audio.play(Sound.GIGGLE)``

:param source: Un ``Sound`` integrado, como ``Sound.GIGGLE``, un ``SoundEffect`` o datos de muestra como un iterable de objetos ``AudioFrame``.
:param wait: Si ``wait`` es ``True``, esta función se bloqueará hasta que el sonido haya finalizado.
:param pin: Se puede utilizar un argumento opcional para especificar el pin de salida y anular el valor predeterminado ``pin0``. Si no queremos que se reproduzca ningún sonido, podemos utilizar ``pin=None``.
:param return_pin: Especifica un pin del conector diferencial para conectar un altavoz externo en lugar de tierra. Esto se ignora en la revisión **V3**."""

def is_playing() -> bool:
    """Comprueba si se está reproduciendo un sonido.

Example: ``audio.is_playing()``

:return: ``True`` if audio is playing, otherwise ``False``."""
    ...

def stop() -> None:
    """Detener toda la reproducción de audio.

Example: ``audio.stop()``"""
    ...

class SoundEffect:
    """Un efecto de sonido compuesto por un conjunto de parámetros configurados mediante el constructor o los atributos."""
    WAVEFORM_SINE: ClassVar[int]
    """Opción de onda sinusoidal utilizada para el parámetro ``waveform``."""
    WAVEFORM_SAWTOOTH: ClassVar[int]
    """Opción de onda dentada utilizada para el parámetro ``waveform``."""
    WAVEFORM_TRIANGLE: ClassVar[int]
    """Opción de onda triangular utilizada para el parámetro ``waveform``."""
    WAVEFORM_SQUARE: ClassVar[int]
    """Opción de onda cuadrada utilizada para el parámetro ``waveform``."""
    WAVEFORM_NOISE: ClassVar[int]
    """Opción de ruido utilizada para el parámetro ``waveform``."""
    SHAPE_LINEAR: ClassVar[int]
    """Opción de interpolación lineal utilizada para el parámetro ``shape``."""
    SHAPE_CURVE: ClassVar[int]
    """Opción de interpolación de curvas utilizada para el parámetro ``shape``."""
    SHAPE_LOG: ClassVar[int]
    """Opción de interpolación logarítmica utilizada para el parámetro ``shape``."""
    FX_NONE: ClassVar[int]
    """Opción sin efecto utilizada para el parámetro ``fx``."""
    FX_TREMOLO: ClassVar[int]
    """Opción de efecto Tremelo utilizada para el parámetro ``fx``."""
    FX_VIBRATO: ClassVar[int]
    """Opción de efecto vibrato utilizada para el parámetro ``fx``."""
    FX_WARBLE: ClassVar[int]
    """Opción de efecto Warble utilizada para el parámetro ``fx``."""
    freq_start: int
    """Frecuencia inicial en hercios (Hz), un número entre ``0`` y ``9999``."""
    freq_end: int
    """Frecuencia final en hercios (Hz), un número entre ``0`` y ``9999``."""
    duration: int
    """Duración del sonido en milisegundos, un número entre ``0`` y ``9999``."""
    vol_start: int
    """Valor inicial del volumen, un número entre ``0`` y ``255``"""
    vol_end: int
    """Valor del volumen final, un número entre ``0`` y ``255``."""
    waveform: int
    """Tipo de forma de onda, uno de estos valores: ``WAVEFORM_SINE``, ``WAVEFORM_SAWTOOTH``, ``WAVEFORM_TRIANGLE``, ``WAVEFORM_SQUARE``, ``WAVEFORM_NOISE`` (ruido generado aleatoriamente)"""
    fx: int
    """Efecto para añadir al sonido, uno de los siguientes valores: ``FX_TREMOLO``, ``FX_VIBRATO``, ``FX_WARBLE`` o ``FX_NONE``."""
    shape: int
    """El tipo de curva de interpolación entre las frecuencias inicial y final; las diferentes formas de onda tienen diferentes tasas de cambio de frecuencia. Uno de los siguientes valores: ``SHAPE_LINEAR``, ``SHAPE_CURVE``, ``SHAPE_LOG``."""

    def __init__(self, freq_start: int=500, freq_end: int=2500, duration: int=500, vol_start: int=255, vol_end: int=0, waveform: int=WAVEFORM_SQUARE, fx: int=FX_NONE, shape: int=SHAPE_LOG):
        """Crear un nuevo efecto de sonido.

Example: ``my_effect = SoundEffect(duration=1000)``

All the parameters are optional, with default values as shown above, and
they can all be modified via attributes of the same name. For example, we
can first create an effect ``my_effect = SoundEffect(duration=1000)``,
and then change its attributes ``my_effect.duration = 500``.

:param freq_start: (freq star) Frecuencia inicial en hercios (Hz), un número entre ``0`` y ``9999``.
:param freq_end: Frecuencia final en hercios (Hz), un número entre ``0`` y ``9999``.
:param duration: Duración del sonido en milisegundos, un número entre ``0`` y ``9999``.
:param vol_start: Valor inicial del volumen, un número entre ``0`` y ``255``.
:param vol_end: (fin del volumen) Valor del volumen final, un número entre ``0`` y ``255``.
:param waveform: Tipo de forma de onda, uno de estos valores: ``WAVEFORM_SINE``, ``WAVEFORM_SAWTOOTH``, ``WAVEFORM_TRIANGLE``, ``WAVEFORM_SQUARE``, ``WAVEFORM_NOISE`` (ruido generado aleatoriamente).
:param fx: Efecto para añadir al sonido, uno de los siguientes valores: ``FX_TREMOLO``, ``FX_VIBRATO``, ``FX_WARBLE`` o ``FX_NONE``.
:param shape: El tipo de curva de interpolación entre las frecuencias inicial y final; las diferentes formas de onda tienen diferentes tasas de cambio de frecuencia. Uno de los siguientes valores: ``SHAPE_LINEAR``, ``SHAPE_CURVE``, ``SHAPE_LOG``."""

    def copy(self) -> SoundEffect:
        """Crea una copia de este ``SoundEffect``.

Example: ``sound_2 = sound_1.copy()``

:return: A copy of the SoundEffect."""

class AudioFrame:
    """Un objeto ``AudioFrame`` es una lista de 32 muestras, cada una de las cuales es un byte sin signo
(número entero entre 0 y 255).

It takes just over 4 ms to play a single frame.

Example::

    frame = AudioFrame()
    for i in range(len(frame)):
        frame[i] = 252 - i * 8"""

    def copyfrom(self, other: AudioFrame) -> None:
        """Sobrescribir los datos de este ``AudioFrame`` con los datos de otra instancia de ``AudioFrame``.

Example: ``my_frame.copyfrom(source_frame)``

:param other: Instancia ``AudioFrame`` desde la que copiar los datos."""

    def __len__(self) -> int:
        ...

    def __setitem__(self, key: int, value: int) -> None:
        ...

    def __getitem__(self, key: int) -> int:
        ...