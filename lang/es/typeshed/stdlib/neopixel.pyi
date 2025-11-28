"""Tiras LED RGB y RGBW direccionables individualmente."""
from .calliope import MicroBitDigitalPin
from typing import Tuple

class NeoPixel:

    def __init__(self, pin: MicroBitDigitalPin, n: int, bpp: int=3) -> None:
        """Inicializar una nueva tira de LED Neopixel controlada mediante un pin.

Example: ``np = neopixel.NeoPixel(pin0, 8)``

To support RGBW neopixels, a third argument can be passed to
``NeoPixel`` to indicate the number of bytes per pixel (``bpp``).
For RGBW, this is is 4 rather than the default of 3 for RGB and GRB.

Each pixel is addressed by a position (starting from 0). Neopixels are
given RGB (red, green, blue) / RGBW (red, green, blue, white) values
between 0-255 as a tuple. For example, in RGB, ``(255,255,255)`` is
white. In RGBW, ``(255,255,255,0)`` or ``(0,0,0,255)`` is white.

See `the online docs <https://microbit-micropython.readthedocs.io/en/v2-docs/neopixel.html>`_ for warnings and other advice.

:param pin: El pin que controla la tira de neopíxeles.
:param n: El número de neopíxeles en la tira.
:param bpp: Bytes por píxel. Para compatibilidad con RGBW neopixel, pase 4 en lugar del valor predeterminado de 3 para RGB y GRB."""
        ...

    def clear(self) -> None:
        """Borrar todos los píxeles.

Example: ``np.clear()``"""
        ...

    def show(self) -> None:
        """Mostrar los píxeles.

Example: ``np.show()``

Must be called for any updates to become visible."""
        ...

    def write(self) -> None:
        """Mostrar los píxeles (solo Calliope mini V3).

Example: ``np.write()``

Must be called for any updates to become visible.

Equivalent to ``show``."""
        ...

    def fill(self, colour: Tuple[int, ...]) -> None:
        """Colorea todos los píxeles con un valor RGB/RGBW determinado.

Example: ``np.fill((0, 0, 255))``

:param colour: Una tupla de la misma longitud que el número de bytes por píxel (bpp).

Use in conjunction with ``show()`` to update the neopixels."""
        ...

    def __setitem__(self, key: int, value: Tuple[int, ...]) -> None:
        """Establecer un color de píxel.

Example: ``np[0] = (255, 0, 0)``

:param key: El número de píxeles.
:param value: El color."""

    def __getitem__(self, key: int) -> Tuple[int, ...]:
        """Obtener un color de píxel.

Example: ``r, g, b = np[0]``

:param key: El número de píxeles.
:return: The colour tuple."""

    def __len__(self) -> int:
        """Get length of this pixel strip.

Example: ``len(np)``"""