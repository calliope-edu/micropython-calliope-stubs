"""Pinnen, afbeeldingen, geluiden, temperatuur en volume."""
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
    """Plan om een functie uit te voeren op het interval dat is opgegeven door de tijdsargumenten **alleen V3**. (voer uit elke)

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

:param callback: Functie die op het opgegeven interval wordt aangeroepen. Weglaten bij gebruik als decorator.
:param days: (dagen) Stelt het daginterval in voor de planning.
:param h: (u) Stelt het uurinterval in voor de planning.
:param min: Stelt het minuteninterval in voor de planning.
:param s: Stelt het secondeninterval in voor de planning.
:param ms: Stelt het millisecondeninterval in voor de planning."""

def panic(n: int) -> None:
    """Ga naar paniekmodus. (paniek)

Example: ``panic(127)``

:param n: Een willekeurig geheel getal <= 255 om een status aan te geven.

Requires restart."""

def reset() -> None:
    """Herstart het bord."""

@overload
def scale(value: float, from_: Tuple[float, float], to: Tuple[int, int]) -> int:
    """Converteert een waarde van een bereik naar een geheel getal bereik. (schaal)

Example: ``volume = scale(accelerometer.get_x(), from_=(-2000, 2000), to=(0, 255))``

For example, to convert an accelerometer X value to a speaker volume.

If one of the numbers in the ``to`` parameter is a floating point
(i.e a decimal number like ``10.0``), this function will return a
floating point number.

    temp_fahrenheit = scale(30, from_=(0.0, 100.0), to=(32.0, 212.0))

:param value: (waarde) Een getal om te converteren.
:param from_: (van) Een tuple die het bereik definieert waaruit wordt geconverteerd.
:param to: (naar) Een tuple die het bereik definieert waarnaar wordt geconverteerd.
:return: The ``value`` converted to the ``to`` range."""

@overload
def scale(value: float, from_: Tuple[float, float], to: Tuple[float, float]) -> float:
    """Converteert een waarde van een bereik naar een drijvendekomma-bereik. (schaal)

Example: ``temp_fahrenheit = scale(30, from_=(0.0, 100.0), to=(32.0, 212.0))``

For example, to convert temperature from a Celsius scale to Fahrenheit.

If one of the numbers in the ``to`` parameter is a floating point
(i.e a decimal number like ``10.0``), this function will return a
floating point number.
If they are both integers (i.e ``10``), it will return an integer::

    returns_int = scale(accelerometer.get_x(), from_=(-2000, 2000), to=(0, 255))

:param value: (waarde) Een getal om te converteren.
:param from_: (van) Een tuple die het bereik definieert waaruit wordt geconverteerd.
:param to: (naar) Een tuple die het bereik definieert waarnaar wordt geconverteerd.
:return: The ``value`` converted to the ``to`` range."""

def sleep(n: float) -> None:
    """Wacht ``n`` milliseconden. (slaap)

Example: ``sleep(1000)``

:param n: Het aantal milliseconden om te wachten

One second is 1000 milliseconds, so::

    calliope.sleep(1000)

will pause the execution for one second."""

def running_time() -> int:
    """Haal de looptijd van het bord op. (looptijd)

:return: The number of milliseconds since the board was switched on or restarted."""

def temperature() -> int:
    """Haal de temperatuur van de Calliope mini op in graden Celsius. (temperatuur)"""

def set_volume(v: int) -> None:
    """Stelt het volume in. (stel volume in)

Example: ``set_volume(127)``

:param v: een waarde tussen 0 (laag) en 255 (hoog).

Out of range values will be clamped to 0 or 255.

**V3** only."""
    ...

class Button:
    """De klasse voor de knoppen ``button_a`` en ``button_b``. (knop)"""

    def is_pressed(self) -> bool:
        """Controleer of de knop is ingedrukt. (is ingedrukt)

:return: ``True`` if the specified button ``button`` is pressed, and ``False`` otherwise."""
        ...

    def was_pressed(self) -> bool:
        """Controleer of de knop is ingedrukt sinds het apparaat is gestart of sinds de laatste keer dat deze methode werd aangeroepen. (was ingedrukt)

Calling this method will clear the press state so
that the button must be pressed again before this method will return
``True`` again.

:return: ``True`` if the specified button ``button`` was pressed, and ``False`` otherwise"""
        ...

    def get_presses(self) -> int:
        """Haal het totaal aantal keren dat op de knop is gedrukt op en zet dit totaal terug naar nul voordat het wordt geretourneerd. (haal aantal drukken op)

:return: The number of presses since the device started or the last time this method was called"""
        ...
button_a: Button
"""Het linkerknop-``Button`` object. (knop a)"""
button_b: Button
"""Het rechterknop-``Button`` object. (knop b)"""

class MicroBitDigitalPin:
    """Een digitale pin. (calliopeminidigitalpin)

Some pins support analog and touch features using the ``MicroBitAnalogDigitalPin`` and ``MicroBitTouchPin`` subclasses."""
    NO_PULL: int
    PULL_UP: int
    PULL_DOWN: int

    def read_digital(self) -> int:
        """Haal de digitale waarde van de pin op. (lees digitaal)

Example: ``value = pin0.read_digital()``

:return: 1 if the pin is high, and 0 if it's low."""
        ...

    def write_digital(self, value: int) -> None:
        """Stel de digitale waarde van de pin in. (schrijf digitaal)

Example: ``pin0.write_digital(1)``

:param value: (waarde) 1 om de pin hoog te zetten of 0 om de pin laag te zetten"""
        ...

    def set_pull(self, value: int) -> None:
        """Stel de pull-status in op een van de drie mogelijke waarden: ``PULL_UP``, ``PULL_DOWN`` of ``NO_PULL``. (stel pull in)

Example: ``pin0.set_pull(pin0.PULL_UP)``

:param value: (waarde) De pull-status van de betreffende pin, bijv. ``pin0.PULL_UP``."""
        ...

    def get_pull(self) -> int:
        """Haal de pull-status van een pin op. (haal pull op)

Example: ``pin0.get_pull()``

:return: ``NO_PULL``, ``PULL_DOWN``, or ``PULL_UP``

These are set using the ``set_pull()`` method or automatically configured
when a pin mode requires it."""
        ...

    def get_mode(self) -> str:
        """Geeft de pinmodus terug. (haal modus op)

Example: ``pin0.get_mode()``

When a pin is used for a specific function, like
writing a digital value, or reading an analog value, the pin mode
changes.

:return: ``"unused"``, ``"analog"``, ``"read_digital"``, ``"write_digital"``, ``"display"``, ``"button"``, ``"music"``, ``"audio"``, ``"touch"``, ``"i2c"``, or ``"spi"``"""
        ...

    def write_analog(self, value: int) -> None:
        """Geeft een PWM-signaal op de pin, met een duty-cycle evenredig aan ``value``. (schrijf analoog)

Example: ``pin0.write_analog(254)``

:param value: (waarde) Een geheel getal of een kommagetal tussen 0 (0% duty-cycle) en 1023 (100% duty-cycle)."""

    def set_analog_period(self, period: int) -> None:
        """Stel de periode van het PWM-signaal in op ``period`` milliseconden. (stel analoge periode in)

Example: ``pin0.set_analog_period(10)``

:param period: (periode) De periode in milliseconden met een minimale geldige waarde van 1 ms."""

    def set_analog_period_microseconds(self, period: int) -> None:
        """Stel de periode van het PWM-signaal in op ``period`` microseconden. (stel analoge periode in microseconden in)

Example: ``pin0.set_analog_period_microseconds(512)``

:param period: (periode) De periode in microseconden met een minimale geldige waarde van 256 µs."""

class MicroBitAnalogDigitalPin(MicroBitDigitalPin):
    """Een pin met analoge en digitale functies. (calliopeminianalogdigitalpin)"""

    def read_analog(self) -> int:
        """Lees de spanning die op de pin is toegepast. (lees analoog)

Example: ``pin0.read_analog()``

:return: An integer between 0 (meaning 0V) and 1023 (meaning 3.3V)."""

class MicroBitTouchPin(MicroBitAnalogDigitalPin):
    """Een pin met analoge, digitale en aanraakfuncties. (calliopeminitouchpin)"""
    CAPACITIVE: int
    RESISTIVE: int

    def is_touched(self) -> bool:
        """Controleer of de pin wordt aangeraakt. (wordt aangeraakt)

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
        """Stel de aanraakmodus voor de pin in. (stel aanraakmodus in)

Example: ``pin0.set_touch_mode(pin0.CAPACITIVE)``

The default touch mode for the pins on the edge connector is
``resistive``. The default for the logo pin **V3** is ``capacitive``.

:param value: (waarde) ``CAPACITIVE`` of ``RESISTIVE`` van de betreffende pin."""
        ...
pin0: MicroBitTouchPin
"""Pin met digitale, analoge en aanraakfuncties."""
pin1: MicroBitTouchPin
"""Pin met digitale, analoge en aanraakfuncties."""
pin2: MicroBitTouchPin
"""Pin met digitale, analoge en aanraakfuncties."""
pin3: MicroBitTouchPin
"""Pin met digitale, analoge en aanraakfuncties."""
pin4: MicroBitAnalogDigitalPin
"""Pin met digitale en analoge functies."""
pin5: MicroBitDigitalPin
"""Pin met digitale functies."""
pin6: MicroBitDigitalPin
"""Pin met digitale functies."""
pin7: MicroBitDigitalPin
"""Pin met digitale functies."""
pin8: MicroBitDigitalPin
"""Pin met digitale functies."""
pin9: MicroBitDigitalPin
"""Pin met digitale functies."""
pin10: MicroBitAnalogDigitalPin
"""Pin met digitale en analoge functies."""
pin11: MicroBitDigitalPin
"""Pin met digitale functies."""
pin12: MicroBitDigitalPin
"""Pin met digitale functies."""
pin13: MicroBitDigitalPin
"""Pin met digitale functies."""
pin14: MicroBitDigitalPin
"""Pin met digitale functies."""
pin15: MicroBitDigitalPin
"""Pin met digitale functies."""
pin16: MicroBitAnalogDigitalPin
"""Pin met digitale en analoge functies."""
pin17: MicroBitDigitalPin
"""Pin met digitale functies."""
pin18: MicroBitAnalogDigitalPin
"""Pin met digitale en analoge functies."""
pin19: MicroBitDigitalPin
"""Pin met digitale functies."""
pin20: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_logo: MicroBitTouchPin
"""Een aanraakgevoelige logo-pin aan de achterkant van de Calliope mini, die standaard is ingesteld op capacitieve aanraakmodus."""
pin_RGB: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_speaker: MicroBitAnalogDigitalPin
"""Een pin om de Calliope mini-luidspreker aan te sturen.

This API is intended only for use in Pulse-Width Modulation pin operations e.g. pin_speaker.write_analog(128).
"""
pin_M0_SPEED: MicroBitDigitalPin
"""Pin met digitale functies. (pin m0 snelheid)"""
pin_M0_DIR: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_M1_SPEED: MicroBitDigitalPin
"""Pin met digitale functies. (pin m1 snelheid)"""
pin_M1_DIR: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_A0_SDA: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_A0_SCL: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_A1_RX: MicroBitAnalogDigitalPin
"""Pin met digitale functies."""
pin_A1_TX: MicroBitDigitalPin
"""Pin met digitale functies."""
pin_M_MODE: MicroBitDigitalPin
"""Pin met digitale functies. (pin m modus)"""

class Image:
    """Een afbeelding om op het Calliope mini LED-display te tonen. (afbeelding)

Given an image object it's possible to display it via the ``display`` API::

    display.show(Image.HAPPY)"""
    HEART: Image
    """Hartafbeelding. (hart)"""
    HEART_SMALL: Image
    """Kleine hartafbeelding. (hart klein)"""
    HAPPY: Image
    """Blij gezicht-afbeelding. (blij)"""
    SMILE: Image
    """Glimlachend gezicht-afbeelding. (glimlach)"""
    SAD: Image
    """Verdrietig gezicht-afbeelding. (verdrietig)"""
    CONFUSED: Image
    """Verward gezicht-afbeelding. (verward)"""
    ANGRY: Image
    """Boos gezicht-afbeelding. (boos)"""
    ASLEEP: Image
    """Slapend gezicht-afbeelding. (slapend)"""
    SURPRISED: Image
    """Verrast gezicht-afbeelding. (verrast)"""
    SILLY: Image
    """Gek gezicht-afbeelding. (gek)"""
    FABULOUS: Image
    """Gezicht met zonnebril-afbeelding. (fantastisch)"""
    MEH: Image
    """Ongeïnteresseerd gezicht-afbeelding."""
    YES: Image
    """Vinkje-afbeelding. (ja)"""
    NO: Image
    """Kruis-afbeelding. (nee)"""
    CLOCK12: Image
    """Afbeelding met lijn die naar 12 uur wijst. (klok12)"""
    CLOCK11: Image
    """Afbeelding met lijn die naar 11 uur wijst. (klok11)"""
    CLOCK10: Image
    """Afbeelding met lijn die naar 10 uur wijst. (klok10)"""
    CLOCK9: Image
    """Afbeelding met lijn die naar 9 uur wijst. (klok9)"""
    CLOCK8: Image
    """Afbeelding met lijn die naar 8 uur wijst. (klok8)"""
    CLOCK7: Image
    """Afbeelding met lijn die naar 7 uur wijst. (klok7)"""
    CLOCK6: Image
    """Afbeelding met lijn die naar 6 uur wijst. (klok6)"""
    CLOCK5: Image
    """Afbeelding met lijn die naar 5 uur wijst. (klok5)"""
    CLOCK4: Image
    """Afbeelding met lijn die naar 4 uur wijst. (klok4)"""
    CLOCK3: Image
    """Afbeelding met lijn die naar 3 uur wijst. (klok3)"""
    CLOCK2: Image
    """Afbeelding met lijn die naar 2 uur wijst. (klok2)"""
    CLOCK1: Image
    """Afbeelding met lijn die naar 1 uur wijst. (klok1)"""
    ARROW_N: Image
    """Afbeelding van een pijl die naar het noorden wijst. (pijl n)"""
    ARROW_NE: Image
    """Afbeelding van een pijl die naar het noordoosten wijst. (pijl no)"""
    ARROW_E: Image
    """Afbeelding van een pijl die naar het oosten wijst. (pijl o)"""
    ARROW_SE: Image
    """Afbeelding van een pijl die naar het zuidoosten wijst. (pijl zo)"""
    ARROW_S: Image
    """Afbeelding van een pijl die naar het zuiden wijst. (pijl z)"""
    ARROW_SW: Image
    """Afbeelding van een pijl die naar het zuidwesten wijst. (pijl zw)"""
    ARROW_W: Image
    """Afbeelding van een pijl die naar het westen wijst. (pijl w)"""
    ARROW_NW: Image
    """Afbeelding van een pijl die naar het noordwesten wijst. (pijl nw)"""
    TRIANGLE: Image
    """Afbeelding van een driehoek die omhoog wijst. (driehoek)"""
    TRIANGLE_LEFT: Image
    """Afbeelding van een driehoek in de linkerbovenhoek. (driehoek links)"""
    CHESSBOARD: Image
    """Afwisselende LEDs verlicht in een schaakbordpatroon. (schaakbord)"""
    DIAMOND: Image
    """Diamantafbeelding. (diamant)"""
    DIAMOND_SMALL: Image
    """Kleine diamantafbeelding. (diamant klein)"""
    SQUARE: Image
    """Vierkantafbeelding. (vierkant)"""
    SQUARE_SMALL: Image
    """Kleine vierkantafbeelding. (vierkant klein)"""
    RABBIT: Image
    """Konijnafbelding. (konijn)"""
    COW: Image
    """Koeafbeelding. (koe)"""
    MUSIC_CROTCHET: Image
    """Kwartnootafbeelding. (muziek kwartnoot)"""
    MUSIC_QUAVER: Image
    """Achtste noot-afbeelding. (muziek achtste noot)"""
    MUSIC_QUAVERS: Image
    """Paar achtste noten-afbeelding. (muziek achtste noten)"""
    PITCHFORK: Image
    """Hooivorkafbeelding. (hooivork)"""
    XMAS: Image
    """Kerstboomafbeelding. (kerst)"""
    PACMAN: Image
    """Pac-Man arcade karakterafbeelding."""
    TARGET: Image
    """Doelwitafbeelding. (doelwit)"""
    TSHIRT: Image
    """T-shirtafbeelding."""
    ROLLERSKATE: Image
    """Rolschaatsafbeelding. (rolschaats)"""
    DUCK: Image
    """Eendafbeelding. (eend)"""
    HOUSE: Image
    """Huisafbeelding. (huis)"""
    TORTOISE: Image
    """Schildpadafbeelding. (schildpad)"""
    BUTTERFLY: Image
    """Vlinderafbeelding. (vlinder)"""
    STICKFIGURE: Image
    """Afbeelding van een stokfiguur. (stokfiguur)"""
    GHOST: Image
    """Spookafbeelding. (spook)"""
    SWORD: Image
    """Zwaardafbeelding. (zwaard)"""
    GIRAFFE: Image
    """Giraffeafbeelding."""
    SKULL: Image
    """Schedelafbeelding. (schedel)"""
    UMBRELLA: Image
    """Parapluafbeelding. (paraplu)"""
    SNAKE: Image
    """Slangafbeelding. (slang)"""
    SCISSORS: Image
    """Schaarafbeelding. (schaar)"""
    ALL_CLOCKS: List[Image]
    """Een lijst met alle CLOCK_-afbeeldingen in volgorde. (alle klokken)"""
    ALL_ARROWS: List[Image]
    """Een lijst met alle ARROW_-afbeeldingen in volgorde. (alle pijlen)"""

    @overload
    def __init__(self, string: str) -> None:
        """Maak een afbeelding van een tekenreeks die beschrijft welke LEDs branden.

``string`` has to consist of digits 0-9 arranged into lines,
describing the image, for example::

    image = Image("90009:"
                  "09090:"
                  "00900:"
                  "09090:"
                  "90009")

will create a 5×5 image of an X. The end of a line is indicated by a
colon. It's also possible to use newlines (\\n) insead of the colons.

:param string: De tekenreeks die de afbeelding beschrijft."""
        ...

    @overload
    def __init__(self, width: int=5, height: int=5, buffer: ReadableBuffer=None) -> None:
        """Maak een lege afbeelding met ``width`` kolommen en ``height`` rijen.

:param width: (breedte) Optionele breedte van de afbeelding
:param height: (hoogte) Optionele hoogte van de afbeelding
:param buffer: Optionele array of bytes van ``width``×``height`` gehele getallen in het bereik 0-9 om de afbeelding te initialiseren

Examples::

    Image(2, 2, b'\x08\x08\x08\x08')
    Image(2, 2, bytearray([9,9,9,9]))

These create 2 x 2 pixel images at full brightness."""
        ...

    def width(self) -> int:
        """Haal het aantal kolommen op. (breedte)

:return: The number of columns in the image"""
        ...

    def height(self) -> int:
        """Haal het aantal rijen op. (hoogte)

:return: The number of rows in the image"""
        ...

    def set_pixel(self, x: int, y: int, value: int) -> None:
        """Stel de helderheid van een pixel in. (stel pixel in)

Example: ``my_image.set_pixel(0, 0, 9)``

:param x: Het kolomnummer
:param y: Het rijnummer
:param value: (waarde) De helderheid als een geheel getal tussen 0 (donker) en 9 (helder)

This method will raise an exception when called on any of the built-in
read-only images, like ``Image.HEART``."""
        ...

    def get_pixel(self, x: int, y: int) -> int:
        """Haal de helderheid van een pixel op. (haal pixel op)

Example: ``my_image.get_pixel(0, 0)``

:param x: Het kolomnummer
:param y: Het rijnummer
:return: The brightness as an integer between 0 and 9."""
        ...

    def shift_left(self, n: int) -> Image:
        """Maak een nieuwe afbeelding door het beeld naar links te verschuiven. (verschuif naar links)

Example: ``Image.HEART_SMALL.shift_left(1)``

:param n: Het aantal kolommen om te verschuiven
:return: The shifted image"""
        ...

    def shift_right(self, n: int) -> Image:
        """Maak een nieuwe afbeelding door het beeld naar rechts te verschuiven. (verschuif naar rechts)

Example: ``Image.HEART_SMALL.shift_right(1)``

:param n: Het aantal kolommen om te verschuiven
:return: The shifted image"""
        ...

    def shift_up(self, n: int) -> Image:
        """Maak een nieuwe afbeelding door het beeld omhoog te verschuiven. (verschuif omhoog)

Example: ``Image.HEART_SMALL.shift_up(1)``

:param n: Het aantal rijen om te verschuiven
:return: The shifted image"""
        ...

    def shift_down(self, n: int) -> Image:
        """Maak een nieuwe afbeelding door het beeld omlaag te verschuiven. (verschuif omlaag)

Example: ``Image.HEART_SMALL.shift_down(1)``

:param n: Het aantal rijen om te verschuiven
:return: The shifted image"""
        ...

    def crop(self, x: int, y: int, w: int, h: int) -> Image:
        """Maak een nieuwe afbeelding door het beeld bij te snijden. (bijsnijden)

Example: ``Image.HEART.crop(1, 1, 3, 3)``

:param x: De kolomoffset van de uitsnede
:param y: De rijoffset van de uitsnede
:param w: De breedte van de uitsnede
:param h: De hoogte van de uitsnede
:return: The new image"""
        ...

    def copy(self) -> Image:
        """Maak een exacte kopie van de afbeelding. (kopieer)

Example: ``Image.HEART.copy()``

:return: The new image"""
        ...

    def invert(self) -> Image:
        """Maak een nieuwe afbeelding door de helderheid van de pixels in de bronafbeelding om te keren.

Example: ``Image.SMALL_HEART.invert()``

:return: The new image."""
        ...

    def fill(self, value: int) -> None:
        """Stel de helderheid in van alle pixels in de afbeelding. (vul)

Example: ``my_image.fill(5)``

:param value: (waarde) De nieuwe helderheid als een getal tussen 0 (donker) en 9 (helder).

This method will raise an exception when called on any of the built-in
read-only images, like ``Image.HEART``."""
        ...

    def blit(self, src: Image, x: int, y: int, w: int, h: int, xdest: int=0, ydest: int=0) -> None:
        """Kopieer een gebied van een andere afbeelding in deze afbeelding.

Example: ``my_image.blit(Image.HEART, 1, 1, 3, 3, 1, 1)``

:param src: De bronafbeelding
:param x: De beginkolomoffset in de bronafbeelding
:param y: De beginrijoffset in de bronafbeelding
:param w: Het aantal kolommen om te kopiëren
:param h: Het aantal rijen om te kopiëren
:param xdest: De kolomoffset die in deze afbeelding moet worden aangepast
:param ydest: De rijoffset die in deze afbeelding moet worden aangepast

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
        """Verkrijg een compacte tekenreeksrepresentatie van de afbeelding."""
        ...

    def __str__(self) -> str:
        """Verkrijg een leesbare tekenreeksrepresentatie van de afbeelding."""
        ...

    def __add__(self, other: Image) -> Image:
        """Maak een nieuwe afbeelding door de helderheidswaarden van de twee afbeeldingen per pixel op te tellen.

Example: ``Image.HEART + Image.HAPPY``

:param other: De afbeelding die moet worden opgeteld."""
        ...

    def __sub__(self, other: Image) -> Image:
        """Maak een nieuwe afbeelding door de helderheidswaarden van de andere afbeelding van deze afbeelding af te trekken.

Example: ``Image.HEART - Image.HEART_SMALL``

:param other: De afbeelding die moet worden afgetrokken."""
        ...

    def __mul__(self, n: float) -> Image:
        """Maak een nieuwe afbeelding door de helderheid van elke pixel te vermenigvuldigen met ``n``.

Example: ``Image.HEART * 0.5``

:param n: De waarde waarmee vermenigvuldigd wordt."""
        ...

    def __truediv__(self, n: float) -> Image:
        """Maak een nieuwe afbeelding door de helderheid van elke pixel te delen door ``n``.

Example: ``Image.HEART / 2``

:param n: De waarde waarmee gedeeld wordt."""
        ...

class SoundEvent:
    LOUD: SoundEvent
    """Vertegenwoordigt de overgang van geluidsgebeurtenissen, van ``quiet`` naar ``loud`` zoals klappen of roepen. (luid)"""
    QUIET: SoundEvent
    """Vertegenwoordigt de overgang van geluidsgebeurtenissen, van ``loud`` naar ``quiet`` zoals spreken of achtergrondmuziek. (stil)"""

class Sound:
    """De ingebouwde geluiden kunnen worden afgespeeld met ``audio.play(Sound.NAME)``. (geluid)"""
    GIGGLE: Sound
    """Giechelgeluid. (giechelen)"""
    HAPPY: Sound
    """Blij geluid. (blij)"""
    HELLO: Sound
    """Begroetingsgeluid. (hallo)"""
    MYSTERIOUS: Sound
    """Mysterieus geluid. (mysterieus)"""
    SAD: Sound
    """Verdrietig geluid. (verdrietig)"""
    SLIDE: Sound
    """Glijdend geluid. (glijden)"""
    SOARING: Sound
    """Zwevend geluid. (zweven)"""
    SPRING: Sound
    """Veer-geluid. (veer)"""
    TWINKLE: Sound
    """Twinkelend geluid. (twinkel)"""
    YAWN: Sound
    """Geeuwend geluid. (geeuwen)"""