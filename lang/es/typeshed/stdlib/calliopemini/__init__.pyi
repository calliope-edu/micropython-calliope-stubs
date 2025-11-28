"""Pines, imágenes, sonidos, temperatura y volumen."""
from typing import Any, Callable, List, Optional, Tuple, Union, overload
from _typeshed import ReadableBuffer
from . import accelerometer as accelerometer
from . import audio as audio
from . import compass as compass
from . import display as display
from . import i2c as i2c
from . import microphone as microphone
from . import speaker as speaker
from . import spi as spi
from . import uart as uart

def run_every(callback: Optional[Callable[[], None]]=None, days: int=0, h: int=0, min: int=0, s: int=0, ms: int=0) -> Callable[[Callable[[], None]], Callable[[], None]]:
    """Programa la ejecución de una función en el intervalo especificado por los argumentos de tiempo **Sólo V2**.

Example: ``run_every(my_logging, min=5)``

``run_every`` can be used in two ways:

As a Decorator - placed on top of the function to schedule. For example::

    @run_every(h=1, min=20, s=30, ms=50)
    def my_function():
        # Do something here

As a Function - passing the callback as a positional argument. For example::

    def my_function():
        # Do something here
    run_every(my_function, s=30)

Each argument corresponds to a different time unit and they are additive.
So ``run_every(min=1, s=30)`` schedules the callback every minute and a half.

When an exception is thrown inside the callback function it deschedules the
function. To avoid this you can catch exceptions with ``try/except``.

:param callback: Función a llamar en el intervalo proporcionado. Omitir cuando se utiliza como un decorador.
:param days: Configura la marca del día para la programación.
:param h: Configura la marca de la hora para la programación.
:param min: Configura la marca de los minutos para la programación.
:param s: Configura la segunda marca para la programación.
:param ms: Configura la marca de los milisegundos para la programación."""

def panic(n: int) -> None:
    """Entra en modo pánico.

Example: ``panic(127)``

:param n: Un entero arbitrario <= 255 para indicar un estado.

Requires restart."""

def reset() -> None:
    """Reiniciar la placa."""

@overload
def scale(value: float, from_: Tuple[float, float], to: Tuple[int, int]) -> int:
    """Convierte un valor de un rango a un rango de números enteros.

Example: ``volume = scale(accelerometer.get_x(), from_=(-2000, 2000), to=(0, 255))``

For example, to convert an accelerometer X value to a speaker volume.

If one of the numbers in the ``to`` parameter is a floating point
(i.e a decimal number like ``10.0``), this function will return a
floating point number.

    temp_fahrenheit = scale(30, from_=(0.0, 100.0), to=(32.0, 212.0))

:param value: Un número a convertir.
:param from_: Una tupla para definir el rango al que convertir.
:param to: Una tupla para definir el rango al que convertir.
:return: The ``value`` converted to the ``to`` range."""

@overload
def scale(value: float, from_: Tuple[float, float], to: Tuple[float, float]) -> float:
    """Convierte un valor de un rango a un rango de números enteros.

Example: ``temp_fahrenheit = scale(30, from_=(0.0, 100.0), to=(32.0, 212.0))``

For example, to convert temperature from a Celsius scale to Fahrenheit.

If one of the numbers in the ``to`` parameter is a floating point
(i.e a decimal number like ``10.0``), this function will return a
floating point number.
If they are both integers (i.e ``10``), it will return an integer::

    returns_int = scale(accelerometer.get_x(), from_=(-2000, 2000), to=(0, 255))

:param value: Un número a convertir.
:param from_: Una tupla para definir el rango al que convertir.
:param to: Una tupla para definir el rango al que convertir.
:return: The ``value`` converted to the ``to`` range."""

def sleep(n: float) -> None:
    """Espera por ``n`` milisegundos.

Example: ``sleep(1000)``

:param n: El número de milisegundos a esperar

One second is 1000 milliseconds, so::

    calliope.sleep(1000)

will pause the execution for one second."""

def running_time() -> int:
    """Obtiene el tiempo de funcionamiento de la placa.

:return: The number of milliseconds since the board was switched on or restarted."""

def temperature() -> int:
    """Consiga la temperatura del Calliope mini en grados Celcius."""

def set_volume(v: int) -> None:
    """Establece el volumen.

Example: ``set_volume(127)``

:param v: un valor entre 0 (bajo) y 255 (alto).

Out of range values will be clamped to 0 or 255.

**V3** only."""
    ...

class Button:
    """La clase para los botones ``button_a`` y ``button_b``. (botón)"""

    def is_pressed(self) -> bool:
        """Comprueba si el botón está pulsado (se presiona)

:return: ``True`` if the specified button ``button`` is pressed, and ``False`` otherwise."""
        ...

    def was_pressed(self) -> bool:
        """Comprueba si se ha pulsado el botón desde que se inició el dispositivo o desde la última vez que se llamó a este método. (fue presionado)

Calling this method will clear the press state so
that the button must be pressed again before this method will return
``True`` again.

:return: ``True`` if the specified button ``button`` was pressed, and ``False`` otherwise"""
        ...

    def get_presses(self) -> int:
        """Obtiene el total acumulado de pulsaciones del botón y restablece este total
a cero antes de regresar. (obtener prensas)

:return: The number of presses since the device started or the last time this method was called"""
        ...
button_a: Button
"""El objeto botón izquierdo ``Button``."""
button_b: Button
"""El objeto ``Button`` del botón derecho."""

class MicroBitDigitalPin:
    """Un pin digital.

Some pins support analog and touch features using the ``MicroBitAnalogDigitalPin`` and ``MicroBitTouchPin`` subclasses."""
    NO_PULL: int
    PULL_UP: int
    PULL_DOWN: int

    def read_digital(self) -> int:
        """Obtenga el valor digital del pin.

Example: ``value = pin0.read_digital()``

:return: 1 if the pin is high, and 0 if it's low."""
        ...

    def write_digital(self, value: int) -> None:
        """Establece el valor digital del pin.

Example: ``pin0.write_digital(1)``

:param value: (valor) 1 para establecer el pin en alto o 0 para establecer el pin en bajo"""
        ...

    def set_pull(self, value: int) -> None:
        """Establezca el estado de tracción en uno de los tres valores posibles: ``PULL_UP``, ``PULL_DOWN`` o ``NO_PULL``.

Example: ``pin0.set_pull(pin0.PULL_UP)``

:param value: El estado de tracción del pin correspondiente, por ejemplo, ``pin0.PULL_UP``."""
        ...

    def get_pull(self) -> int:
        """Obtener el estado de tracción en un pin.

Example: ``pin0.get_pull()``

:return: ``NO_PULL``, ``PULL_DOWN``, or ``PULL_UP``

These are set using the ``set_pull()`` method or automatically configured
when a pin mode requires it."""
        ...

    def get_mode(self) -> str:
        """Devuelve el modo de pin.

Example: ``pin0.get_mode()``

When a pin is used for a specific function, like
writing a digital value, or reading an analog value, the pin mode
changes.

:return: ``"unused"``, ``"analog"``, ``"read_digital"``, ``"write_digital"``, ``"display"``, ``"button"``, ``"music"``, ``"audio"``, ``"touch"``, ``"i2c"``, or ``"spi"``"""
        ...

    def write_analog(self, value: int) -> None:
        """Genera una señal PWM en el pin, con un ciclo de trabajo proporcional a ``value``.

Example: ``pin0.write_analog(254)``

:param value: Un número entero o un número de coma flotante entre 0 (ciclo de trabajo del 0 %) y 1023 (ciclo de trabajo del 100 %)."""

    def set_analog_period(self, period: int) -> None:
        """Establezca el periodo de la señal PWM que se emite en ``period`` en milisegundos.

Example: ``pin0.set_analog_period(10)``

:param period: El periodo en milisegundos con un valor mínimo válido de 1 ms."""

    def set_analog_period_microseconds(self, period: int) -> None:
        """Establezca el periodo de la señal PWM que se emite en ``period`` en microsegundos.

Example: ``pin0.set_analog_period_microseconds(512)``

:param period: El periodo en microsegundos con un valor mínimo válido de 256 µs."""

class MicroBitAnalogDigitalPin(MicroBitDigitalPin):
    """Un pin con características analógicas y digitales."""

    def read_analog(self) -> int:
        """Lea el voltaje aplicado al pin.

Example: ``pin0.read_analog()``

:return: An integer between 0 (meaning 0V) and 1023 (meaning 3.3V)."""

class MicroBitTouchPin(MicroBitAnalogDigitalPin):
    """Un pin con funciones analógicas, digitales y táctiles."""
    CAPACITIVE: int
    RESISTIVE: int

    def is_touched(self) -> bool:
        """Comprueba si se está tocando el pin.

Example: ``pin0.is_touched()``

The default touch mode for the pins on the edge connector is ``resistive``.
The default for the logo pin **V3** is ``capacitive``.

**Resistive touch**
This test is done by measuring how much resistance there is between the
pin and ground.  A low resistance gives a reading of ``True``.  To get
a reliable reading using a finger you may need to touch the ground pin
with another part of your body, for example your other hand.

**Capacitive touch**
This test is done by interacting with the electric field of a capacitor
using a finger as a conductor. `Capacitive touch
<https://www.allaboutcircuits.com/technical-articles/introduction-to-capacitive-touch-sensing>`_
does not require you to make a ground connection as part of a circuit.

:return: ``True`` if the pin is being touched with a finger, otherwise return ``False``."""
        ...

    def set_touch_mode(self, value: int) -> None:
        """Configure el modo táctil para el pin.

Example: ``pin0.set_touch_mode(pin0.CAPACITIVE)``

The default touch mode for the pins on the edge connector is
``resistive``. The default for the logo pin **V3** is ``capacitive``.

:param value: ``CAPACITIVO`` o ``RESISTIVO`` desde el pin correspondiente."""
        ...
pin0: MicroBitTouchPin
"""Pin con funciones digitales, analógicas y táctiles."""
pin1: MicroBitTouchPin
"""Pin con funciones digitales, analógicas y táctiles."""
pin2: MicroBitTouchPin
"""Pin con funciones digitales, analógicas y táctiles."""
pin3: MicroBitTouchPin
"""Pin con funciones digitales, analógicas y táctiles."""
pin4: MicroBitAnalogDigitalPin
"""Pin con características digitales y analógicas."""
pin5: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin6: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin7: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin8: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin9: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin10: MicroBitAnalogDigitalPin
"""Pin con características digitales y analógicas."""
pin11: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin12: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin13: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin14: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin15: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin16: MicroBitAnalogDigitalPin
"""Pin con características digitales y analógicas."""
pin17: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin18: MicroBitAnalogDigitalPin
"""Pin con características digitales y analógicas."""
pin19: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin20: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_logo: MicroBitTouchPin
"""Un pin con logotipo sensible al tacto en la parte posterior del Calliope mini, que por defecto está configurado en modo táctil capacitivo."""
pin_RGB: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_speaker: MicroBitAnalogDigitalPin
"""Un pin para conectar el mini altavoz Calliope.

This API is intended only for use in Pulse-Width Modulation pin operations e.g. pin_speaker.write_analog(128).
"""
pin_M0_SPEED: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_M0_DIR: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_M1_SPEED: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_M1_DIR: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_A0_SDA: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_A0_SCL: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_A1_RX: MicroBitAnalogDigitalPin
"""Pin con funciones digitales."""
pin_A1_TX: MicroBitDigitalPin
"""Pin con funciones digitales."""
pin_M_MODE: MicroBitDigitalPin
"""Pin con funciones digitales."""

class Image:
    """Una imagen para mostrar en la pantalla LED Calliope mini.

Given an image object it's possible to display it via the ``display`` API::

    display.show(Image.HAPPY)"""
    HEART: Image
    """Imagen del corazón."""
    HEART_SMALL: Image
    """Imagen de un corazón pequeño."""
    HAPPY: Image
    """Imagen de una cara feliz."""
    SMILE: Image
    """Imagen de una cara sonriente."""
    SAD: Image
    """Imagen de cara triste."""
    CONFUSED: Image
    """Imagen de cara confundida."""
    ANGRY: Image
    """Imagen de cara enfadada."""
    ASLEEP: Image
    """Imagen de una cara durmiendo."""
    SURPRISED: Image
    """Imagen de cara sorprendida."""
    SILLY: Image
    """Imagen de cara tonta."""
    FABULOUS: Image
    """Imagen de gafas de sol."""
    MEH: Image
    """Imagen de rostro indiferente."""
    YES: Image
    """Tick image. (meh)"""
    NO: Image
    """Imagen cruzada."""
    CLOCK12: Image
    """Imagen con una línea que apunta a las 12 en punto."""
    CLOCK11: Image
    """Imagen con una línea apuntando a las 11 en punto."""
    CLOCK10: Image
    """Imagen con una línea apuntando a las 11 en punto."""
    CLOCK9: Image
    """Imagen con una línea apuntando a las 9 en punto."""
    CLOCK8: Image
    """Imagen con una línea que apunta a las 8 en punto. (clock9)"""
    CLOCK7: Image
    """Imagen con una línea que apunta a las 7 en punto."""
    CLOCK6: Image
    """Imagen con una línea que apunta a las 6 en punto."""
    CLOCK5: Image
    """Imagen con una línea que apunta a las 5 en punto."""
    CLOCK4: Image
    """Imagen con una línea apuntando a las 4 en punto. (clock5)"""
    CLOCK3: Image
    """Imagen con una línea apuntando a las 3 en punto. (clock5)"""
    CLOCK2: Image
    """Imagen con una línea apuntando a las 2 en punto."""
    CLOCK1: Image
    """Imagen con una línea apuntando a la 1 en punto."""
    ARROW_N: Image
    """Imagen de una flecha apuntando hacia el norte."""
    ARROW_NE: Image
    """Imagen de una flecha apuntando hacia el noreste."""
    ARROW_E: Image
    """Imagen de una flecha apuntando hacia el este."""
    ARROW_SE: Image
    """Imagen de una flecha apuntando hacia el sureste."""
    ARROW_S: Image
    """Imagen de una flecha apuntando hacia el sur."""
    ARROW_SW: Image
    """Imagen de una flecha apuntando hacia el suroeste."""
    ARROW_W: Image
    """Imagen de una flecha apuntando hacia el oeste."""
    ARROW_NW: Image
    """Imagen de una flecha apuntando hacia el noroeste."""
    TRIANGLE: Image
    """Imagen de un triángulo apuntando hacia arriba."""
    TRIANGLE_LEFT: Image
    """Imagen de un triángulo en la esquina izquierda."""
    CHESSBOARD: Image
    """Los LED alternativos se iluminan siguiendo un patrón de tablero de ajedrez."""
    DIAMOND: Image
    """Imagen de diamante."""
    DIAMOND_SMALL: Image
    """Imagen de un diamante pequeño."""
    SQUARE: Image
    """Imagen cuadrada."""
    SQUARE_SMALL: Image
    """Imagen cuadrada pequeña."""
    RABBIT: Image
    """Imagen de conejo."""
    COW: Image
    """Imagen de una vaca. (rabbit)"""
    MUSIC_CROTCHET: Image
    """Imagen de una nota musical de negra."""
    MUSIC_QUAVER: Image
    """Imagen de una nota musical de cuatro octavas."""
    MUSIC_QUAVERS: Image
    """Imagen de un par de corcheas."""
    PITCHFORK: Image
    """Imagen de Pitchfork."""
    XMAS: Image
    """Imagen de un árbol de Navidad."""
    PACMAN: Image
    """Imagen del personaje Pac-Man de la máquina recreativa."""
    TARGET: Image
    """Imagen objetivo."""
    TSHIRT: Image
    """Imagen de camiseta."""
    ROLLERSKATE: Image
    """Imagen de patines."""
    DUCK: Image
    """Imagen de un pato."""
    HOUSE: Image
    """Imagen de la casa."""
    TORTOISE: Image
    """Tortoise image."""
    BUTTERFLY: Image
    """Butterfly image."""
    STICKFIGURE: Image
    """Stick figure image."""
    GHOST: Image
    """Imagen fantasma. (stickfigure)"""
    SWORD: Image
    """Imagen de espada."""
    GIRAFFE: Image
    """Imagen de una jirafa."""
    SKULL: Image
    """Imagen de calavera."""
    UMBRELLA: Image
    """Imagen de paraguas."""
    SNAKE: Image
    """Imagen de serpiente."""
    SCISSORS: Image
    """Imagen de tijeras."""
    ALL_CLOCKS: List[Image]
    """Una lista que contiene todas las imágenes CLOCK_ en secuencia."""
    ALL_ARROWS: List[Image]
    """Una lista que contiene todas las imágenes ARROW_ en secuencia."""

    @overload
    def __init__(self, string: str) -> None:
        """Crea una imagen a partir de una cadena que describa qué LED están encendidos.

``string`` has to consist of digits 0-9 arranged into lines,
describing the image, for example::

    image = Image("90009:"
                  "09090:"
                  "00900:"
                  "09090:"
                  "90009")

will create a 5×5 image of an X. The end of a line is indicated by a
colon. It's also possible to use newlines (\\n) insead of the colons.

:param string: La cadena que describe la imagen."""
        ...

    @overload
    def __init__(self, width: int=5, height: int=5, buffer: ReadableBuffer=None) -> None:
        """Crea una imagen vacía con ``width`` columnas y ``height`` filas.

:param width: Ancho opcional de la imagen
:param height: Altura opcional de la imagen
:param buffer: Crea una imagen vacía con ``width`` columnas y ``height`` filas.

Examples::

    Image(2, 2, b'\x08\x08\x08\x08')
    Image(2, 2, bytearray([9,9,9,9]))

These create 2 x 2 pixel images at full brightness."""
        ...

    def width(self) -> int:
        """Obtener el número de columnas.

:return: The number of columns in the image"""
        ...

    def height(self) -> int:
        """Obtener el número de filas.

:return: The number of rows in the image"""
        ...

    def set_pixel(self, x: int, y: int, value: int) -> None:
        """Establece el brillo de un píxel.

Example: ``my_image.set_pixel(0, 0, 9)``

:param x: El número de columna
:param y: El número de fila
:param value: El brillo como un número entero entre 0 (oscuro) y 9 (brillante).

This method will raise an exception when called on any of the built-in
read-only images, like ``Image.HEART``."""
        ...

    def get_pixel(self, x: int, y: int) -> int:
        """Obtener el brillo de un píxel.

Example: ``my_image.get_pixel(0, 0)``

:param x: El número de columna
:param y: El número de fila
:return: The brightness as an integer between 0 and 9."""
        ...

    def shift_left(self, n: int) -> Image:
        """Crea una nueva imagen desplazando la imagen hacia la izquierda. (desplazamiento hacia la izquierda)

Example: ``Image.HEART_SMALL.shift_left(1)``

:param n: El número de columnas que se deben desplazar
:return: The shifted image"""
        ...

    def shift_right(self, n: int) -> Image:
        """Crea una nueva imagen desplazando la imagen hacia la derecha.

Example: ``Image.HEART_SMALL.shift_right(1)``

:param n: El número de columnas que se deben desplazar
:return: The shifted image"""
        ...

    def shift_up(self, n: int) -> Image:
        """Crea una nueva imagen desplazando la imagen hacia arriba.

Example: ``Image.HEART_SMALL.shift_up(1)``

:param n: El número de filas que se deben desplazar
:return: The shifted image"""
        ...

    def shift_down(self, n: int) -> Image:
        """Crea una nueva imagen desplazando la imagen hacia abajo.

Example: ``Image.HEART_SMALL.shift_down(1)``

:param n: El número de filas que se deben desplazar
:return: The shifted image"""
        ...

    def crop(self, x: int, y: int, w: int, h: int) -> Image:
        """Crea una nueva imagen recortando la fotografía.

Example: ``Image.HEART.crop(1, 1, 3, 3)``

:param x: La columna de compensación de cultivos
:param y: La fila de compensación del cultivo
:param w: El ancho del cultivo
:param h: La altura del cultivo
:return: The new image"""
        ...

    def copy(self) -> Image:
        """Crea una copia exacta de la imagen.

Example: ``Image.HEART.copy()``

:return: The new image"""
        ...

    def invert(self) -> Image:
        """Crear una nueva imagen invirtiendo el brillo de los píxeles de la
imagen de origen.

Example: ``Image.SMALL_HEART.invert()``

:return: The new image."""
        ...

    def fill(self, value: int) -> None:
        """Establece el brillo de todos los píxeles de la imagen.

Example: ``my_image.fill(5)``

:param value: El nuevo brillo como un número entre 0 (oscuro) y 9 (brillante).

This method will raise an exception when called on any of the built-in
read-only images, like ``Image.HEART``."""
        ...

    def blit(self, src: Image, x: int, y: int, w: int, h: int, xdest: int=0, ydest: int=0) -> None:
        """Copie un área de otra imagen en esta imagen.

Example: ``my_image.blit(Image.HEART, 1, 1, 3, 3, 1, 1)``

:param src: La imagen original
:param x: El desplazamiento de la columna inicial en la imagen de origen.
:param y: El desplazamiento de la fila inicial en la imagen de origen
:param w: El número de columnas que se van a copiar.
:param h: El número de filas que se van a copiar.
:param xdest: El desplazamiento de columna que se va a modificar en esta imagen
:param ydest: El desplazamiento de fila que se va a modificar en esta imagen

Pixels outside the source image are treated as having a brightness of 0.

``shift_left()``, ``shift_right()``, ``shift_up()``, ``shift_down()``
and ``crop()`` can are all implemented by using ``blit()``.

For example, img.crop(x, y, w, h) can be implemented as::

    def crop(self, x, y, w, h):
        res = Image(w, h)
        res.blit(self, x, y, w, h)
        return res"""
        ...

    def __repr__(self) -> str:
        """Obtenga una representación compacta en cadena de la imagen."""
        ...

    def __str__(self) -> str:
        """Obtener una representación legible en forma de cadena de la imagen."""
        ...

    def __add__(self, other: Image) -> Image:
        """Crear una nueva imagen sumando los valores de brillo de las dos
imágenes para cada píxel.

Example: ``Image.HEART + Image.HAPPY``

:param other: La imagen que se va a añadir."""
        ...

    def __sub__(self, other: Image) -> Image:
        """Crear una nueva imagen restando los valores de brillo de la
otra imagen de esta imagen.

Example: ``Image.HEART - Image.HEART_SMALL``

:param other: La imagen que se va a restar."""
        ...

    def __mul__(self, n: float) -> Image:
        """Crea una nueva imagen multiplicando el brillo de cada píxel por
``n``.

Example: ``Image.HEART * 0.5``

:param n: El valor por el que se debe multiplicar."""
        ...

    def __truediv__(self, n: float) -> Image:
        """Cree una nueva imagen dividiendo el brillo de cada píxel por
``n``.

Example: ``Image.HEART / 2``

:param n: El valor por el que se va a dividir."""
        ...

class SoundEvent:
    LOUD: SoundEvent
    """Representa la transición de eventos sonoros, de ``silencioso`` a ``ruidoso``, como aplausos o gritos."""
    QUIET: SoundEvent
    """Representa la transición de eventos sonoros, de ``fuerte`` a ``suave``, como el habla o la música de fondo."""

class Sound:
    """Los sonidos incorporados se pueden reproducir utilizando ``audio.play(Sound.NAME)``."""
    GIGGLE: Sound
    """Sonido de risitas."""
    HAPPY: Sound
    """Sonido alegre."""
    HELLO: Sound
    """Sonido de saludo."""
    MYSTERIOUS: Sound
    """Sonido misterioso."""
    SAD: Sound
    """Sonido triste."""
    SLIDE: Sound
    """Sonido deslizante."""
    SOARING: Sound
    """Sonido ascendente."""
    SPRING: Sound
    """Sonido primaveral."""
    TWINKLE: Sound
    """Sonido centelleante."""
    YAWN: Sound
    """Sonido de bostezo."""