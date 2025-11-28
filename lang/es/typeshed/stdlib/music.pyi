"""Crea y reproduce melodías."""
from typing import Optional, Tuple, Union, List
from .calliope import MicroBitDigitalPin, pin0
DADADADUM: Tuple[str, ...]
"""Melodía: el inicio de la 5.ª Sinfonía en do menor de Beethoven."""
ENTERTAINER: Tuple[str, ...]
"""Melodía: fragmento inicial del clásico ragtime de Scott Joplin «The Entertainer»."""
PRELUDE: Tuple[str, ...]
"""Melodía: el inicio del primer Preludio en Do mayor de los 48 Preludios y Fugas de J. S. Bach."""
ODE: Tuple[str, ...]
"""Melodía: el tema «Oda a la alegría» de la Novena Sinfonía en re menor de Beethoven."""
NYAN: Tuple[str, ...]
"""Melodía: el tema de Nyan Cat (http://www.nyan.cat/).

The composer is unknown. This is fair use for educational porpoises (as they say in New York)."""
RINGTONE: Tuple[str, ...]
"""Melodía: algo que suena como el tono de llamada de un teléfono móvil.

To be used to indicate an incoming message.
"""
FUNK: Tuple[str, ...]
"""Melodía: una línea de bajo funky para agentes secretos y cerebros criminales."""
BLUES: Tuple[str, ...]
"""Melodía: un boogie-woogie de blues de 12 compases con bajo walking."""
BIRTHDAY: Tuple[str, ...]
"""Melodía: «Cumpleaños feliz...»

For copyright status see: http://www.bbc.co.uk/news/world-us-canada-34332853
"""
WEDDING: Tuple[str, ...]
"""Melodía: el coro nupcial de la ópera «Lohengrin» de Wagner."""
FUNERAL: Tuple[str, ...]
"""Melodía: la «marcha fúnebre», también conocida como la Sonata para piano n.º 2 en si bemol menor, op. 35, de Frédéric Chopin."""
PUNCHLINE: Tuple[str, ...]
"""Melodía: un fragmento divertido que indica que se ha hecho una broma."""
PYTHON: Tuple[str, ...]
"""Melodía: Marcha «Liberty Bell» de John Philip Sousa, también conocida como el tema principal de «Monty Python's Flying Circus» (que dio nombre al lenguaje de programación Python)."""
BADDY: Tuple[str, ...]
"""Melodía: entrada de un villano en la época del cine mudo."""
CHASE: Tuple[str, ...]
"""Melodía: escena de persecución de la época del cine mudo."""
BA_DING: Tuple[str, ...]
"""Melodía: una señal breve para indicar que algo ha sucedido."""
WAWAWAWAA: Tuple[str, ...]
"""Melodía: un trombón muy triste."""
JUMP_UP: Tuple[str, ...]
"""Melodía: para usar en un juego, indicando movimiento ascendente."""
JUMP_DOWN: Tuple[str, ...]
"""Melodía: para usar en un juego, indicando un movimiento descendente."""
POWER_UP: Tuple[str, ...]
"""Melodía: una fanfarria para indicar que se ha desbloqueado un logro."""
POWER_DOWN: Tuple[str, ...]
"""Melodía: una triste fanfarria para indicar un logro perdido."""

def set_tempo(ticks: int=4, bpm: int=120) -> None:
    """Establece el tempo aproximado para la reproducción.

Example: ``music.set_tempo(bpm=120)``

:param ticks: El número de tiempos que constituyen un compás.
:param bpm: Un número entero que determina cuántos latidos hay por minuto.

Suggested default values allow the following useful behaviour:

- music.set_tempo() – reset the tempo to default of ticks = 4, bpm = 120
- music.set_tempo(ticks=8) – change the “definition” of a beat
- music.set_tempo(bpm=180) – just change the tempo

To work out the length of a tick in milliseconds is very simple arithmetic:
60000/bpm/ticks_per_beat. For the default values that’s
60000/120/4 = 125 milliseconds or 1 beat = 500 milliseconds."""
    ...

def get_tempo() -> Tuple[int, int]:
    """Obtiene el tempo actual como una tupla de números enteros: ``(ticks, bpm)``.

Example: ``ticks, beats = music.get_tempo()``

:return: The temp as a tuple with two integer values, the ticks then the beats per minute."""
    ...

def play(music: Union[str, List[str], Tuple[str, ...]], pin: Optional[MicroBitDigitalPin]=pin0, wait: bool=True, loop: bool=False) -> None:
    """Reproduce música.

Example: ``music.play(music.NYAN)``

:param music: música especificada en «una notación especial <https://calliope.cc/programmieren/editoren/python/python-api#musicalnotation>»_
:param pin: El pin de salida para usar con un altavoz externo (por defecto ``pin0``), ``None`` para no emitir sonido.
:param wait: Si ``wait`` se establece en ``True``, esta función es bloqueante.
:param loop: Si ``loop`` se establece en ``True``, la melodía se repite hasta que se llama a ``stop`` o se interrumpe la llamada de bloqueo.

Many built-in melodies are defined in this module."""
    ...

def pitch(frequency: int, duration: int=-1, pin: Optional[MicroBitDigitalPin]=pin0, wait: bool=True) -> None:
    """Toca una nota.

Example: ``music.pitch(185, 1000)``

:param frequency: (frecuencia) Una frecuencia entera
:param duration: Una duración de milisegundos. Si es negativo, el sonido es continuo hasta la siguiente llamada o hasta que se llame a ``stop``.
:param pin: Optional output pin (default ``pin0``).
:param wait: If ``wait`` is set to ``True``, this function is blocking.

For example, if the frequency is set to 440 and the length to
1000 then we hear a standard concert A for one second.

You can only play one pitch on one pin at any one time."""
    ...

def stop(pin: Optional[MicroBitDigitalPin]=pin0) -> None:
    """Detiene toda la reproducción de música en el altavoz integrado y cualquier salida de sonido.

Example: ``music.stop()``

:param pin: Se puede proporcionar un argumento opcional para especificar un pin, por ejemplo, ``music.stop(pin1)``."""

def reset() -> None:
    """Restablece los ticks, bpm, duración y octava a sus valores predeterminados.

Example: ``music.reset()``

Values:
- ``ticks = 4``
- ``bpm = 120``
- ``duration = 4``
- ``octave = 4``"""
    ...