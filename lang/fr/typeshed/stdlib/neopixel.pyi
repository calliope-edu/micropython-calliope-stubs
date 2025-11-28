"""Bandes LED RGB et RGBW adressables individuellement."""
from .calliope import MicroBitDigitalPin
from typing import Tuple

class NeoPixel:

    def __init__(self, pin: MicroBitDigitalPin, n: int, bpp: int=3) -> None:
        """Initialiser une nouvelle bande de LED Neopixel contrôlée via une broche.

Example: ``np = neopixel.NeoPixel(pin0, 8)``

To support RGBW neopixels, a third argument can be passed to
``NeoPixel`` to indicate the number of bytes per pixel (``bpp``).
For RGBW, this is is 4 rather than the default of 3 for RGB and GRB.

Each pixel is addressed by a position (starting from 0). Neopixels are
given RGB (red, green, blue) / RGBW (red, green, blue, white) values
between 0-255 as a tuple. For example, in RGB, ``(255,255,255)`` is
white. In RGBW, ``(255,255,255,0)`` or ``(0,0,0,255)`` is white.

See `the online docs <https://microbit-micropython.readthedocs.io/en/v2-docs/neopixel.html>`_ for warnings and other advice.

:param pin: La broche contrôlant la bande néopixel.
:param n: Le nombre de néopixels dans la bande.
:param bpp: Octets par pixel. Pour la prise en charge des néopixels RVBW, passez 4 au lieu de la valeur par défaut 3 pour RVB et GRB."""
        ...

    def clear(self) -> None:
        """Effacer tous les pixels.

Example: ``np.clear()``"""
        ...

    def show(self) -> None:
        """Afficher les pixels.

Example: ``np.show()``

Must be called for any updates to become visible."""
        ...

    def write(self) -> None:
        """Afficher les pixels (Calliope mini V3 uniquement).

Example: ``np.write()``

Must be called for any updates to become visible.

Equivalent to ``show``."""
        ...

    def fill(self, colour: Tuple[int, ...]) -> None:
        """Colorez tous les pixels avec une valeur RVB/RVBW donnée.

Example: ``np.fill((0, 0, 255))``

:param colour: Un tuple de même longueur que le nombre d'octets par pixel (bpp).

Use in conjunction with ``show()`` to update the neopixels."""
        ...

    def __setitem__(self, key: int, value: Tuple[int, ...]) -> None:
        """Définir une couleur de pixel.

Example: ``np[0] = (255, 0, 0)``

:param key: Le nombre de pixels.
:param value: La couleur."""

    def __getitem__(self, key: int) -> Tuple[int, ...]:
        """Obtenir une couleur de pixel.

Example: ``r, g, b = np[0]``

:param key: Le numéro du pixel.
:return: The colour tuple."""

    def __len__(self) -> int:
        """Récupère la longueur de cette bande de pixels.

Example: ``len(np)``"""