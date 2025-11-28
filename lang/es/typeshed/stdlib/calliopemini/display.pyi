"""Muestra texto, imágenes y animaciones en la pantalla LED de 5×5."""
from ..calliope import Image
from typing import Union, overload, Iterable

def get_pixel(x: int, y: int) -> int:
    """Obtener el brillo del LED en la columna ``x`` y la fila ``y``.

Example: ``display.get_pixel(0, 0)``

:param x: La columna de visualización (0..4)
:param y: La fila de visualización (0..4)
:return: A number between 0 (off) and 9 (bright)"""
    ...

def set_pixel(x: int, y: int, value: int) -> None:
    """Establece el brillo del LED en la columna ``x`` y la fila ``y``.

Example: ``display.set_pixel(0, 0, 9)``

:param x: La columna de visualización (0..4)
:param y: La fila de visualización (0..4)
:param value: El brillo entre 0 (apagado) y 9 (brillante)"""
    ...

def clear() -> None:
    """Ajuste el brillo de todos los LED a 0 (apagado).

Example: ``display.clear()``"""
    ...

def show(image: Union[str, float, int, Image, Iterable[Image]], delay: int=400, wait: bool=True, loop: bool=False, clear: bool=False) -> None:
    """Muestra imágenes, letras o dígitos en la pantalla LED.

Example: ``display.show(Image.HEART)``

When ``image`` is an image or a list of images then each image is displayed in turn.
If ``image`` is a string or number, each letter or digit is displayed in turn.

:param image: (Cada letra, dígito o imagen se muestra con un retraso de {{delay}} milisegundos entre ellos.) Una cadena, un número, una imagen o una lista de imágenes para mostrar.
:param delay: Cada letra, dígito o imagen se muestra con un retraso de ``delay`` milisegundos entre ellos.
:param wait: Si ``wait`` es ``True``, esta función se bloqueará hasta que finalice la animación; de lo contrario, la animación se ejecutará en segundo plano.
:param loop: Si ``loop`` es ``True``, la animación se repetirá indefinidamente.
:param clear: Si ``clear`` es ``True``, la pantalla se borrará una vez finalizada la secuencia.

The ``wait``, ``loop`` and ``clear`` arguments must be specified using their keyword."""
    ...

def scroll(text: Union[str, float, int], delay: int=150, wait: bool=True, loop: bool=False, monospace: bool=False) -> None:
    """Desplaza un número o texto por la pantalla LED.

Example: ``display.scroll('Calliope mini')``

:param text: La cadena que se va a desplazar. Si ``text`` es un número entero o flotante, primero se convierte en una cadena utilizando ``str()``.
:param delay: El parámetro ``delay`` controla la velocidad a la que se desplaza el texto.
:param wait: Si ``wait`` es ``True``, esta función se bloqueará hasta que finalice la animación; de lo contrario, la animación se ejecutará en segundo plano.
:param loop: Si ``loop`` es ``True``, la animación se repetirá indefinidamente.
:param monospace: Si ``monospace`` es ``True``, todos los caracteres ocuparán 5 columnas de píxeles de ancho; de lo contrario, habrá exactamente 1 columna de píxeles en blanco entre cada carácter a medida que se desplazan.

The ``wait``, ``loop`` and ``monospace`` arguments must be specified
using their keyword."""
    ...

def on() -> None:
    """Encienda la pantalla LED.

Example: ``display.on()``"""
    ...

def off() -> None:
    """Apague la pantalla LED (al desactivar la pantalla, podrá reutilizar los pines GPIO para otros fines).

Example: ``display.off()``"""
    ...

def is_on() -> bool:
    """Comprueba si la pantalla LED está activada.

Example: ``display.is_on()``

:return: ``True`` if the display is on, otherwise returns ``False``."""
    ...

def read_light_level() -> int:
    """Lea el nivel de luz.

Example: ``display.read_light_level()``

Uses the display's LEDs in reverse-bias mode to sense the amount of light
falling on the display.

:return: An integer between 0 and 255 representing the light level, with larger meaning more light."""
    ...