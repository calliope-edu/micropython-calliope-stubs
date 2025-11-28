"""Communiceer tussen Calliope mini’s via de ingebouwde radio."""
from _typeshed import WriteableBuffer
from typing import Optional, Tuple
RATE_1MBIT: int
"""Constante die een doorvoersnelheid van 1 MBit per seconde aangeeft."""
RATE_2MBIT: int
"""Constante die een doorvoersnelheid van 2 MBit per seconde aangeeft."""

def on() -> None:
    """Zet de radio aan.

Example: ``radio.on()``

This needs to be explicitly called since the radio draws power and takes
up memory that you may otherwise need."""
    ...

def off() -> None:
    """Zet de radio uit en bespaar stroom en geheugen.

Example: ``radio.off()``"""
    ...

def config(length: int=32, queue: int=3, channel: int=7, power: int=6, address: int=1969383796, group: int=0, data_rate: int=RATE_1MBIT) -> None:
    """Configureert de radio.

Example: ``radio.config(group=42)``

The default configuration is suitable for most use.

:param length: (standaard=32) definieert de maximale lengte, in bytes, van een bericht dat via de radio wordt verzonden.
Kan tot 251 bytes lang zijn (254 - 3 bytes voor S0-, LENGTH- en S1-preambles).
:param queue: (standaard=3) specificeert het aantal berichten dat kan worden opgeslagen in de inkomende berichtenwachtrij.
Als er geen ruimte meer is in de wachtrij voor inkomende berichten, wordt het binnenkomende bericht verwijderd.
:param channel: (standaard=7) een geheel getal van 0 tot en met 83 dat een willekeurig "kanaal" definieert waarop de radio is afgestemd.
Berichten worden via dit kanaal verzonden en alleen berichten die via dit kanaal worden ontvangen, worden in de inkomende berichtenwachtrij geplaatst. Elke stap is 1 MHz breed, beginnend bij 2400 MHz.
:param power: (standaard=6) een geheel getal van 0 tot en met 7 dat de signaalsterkte aangeeft bij het uitzenden van een bericht.
Hoe hoger de waarde, hoe sterker het signaal, maar ook hoe meer stroom het apparaat verbruikt. De nummers komen overeen met de volgende lijst van dBm-waarden (decibel milliwatt): -30, -20, -16, -12, -8, -4, 0, 4.
:param address: (standaard=0x75626974) een willekeurige naam, uitgedrukt als een 32-bits adres, die wordt gebruikt om inkomende pakketten op hardwareniveau te filteren, waarbij alleen die worden behouden die overeenkomen met het door jou ingestelde adres.
De standaardwaarde die door andere Calliope mini-gerelateerde platforms wordt gebruikt, is hier ook de standaardinstelling.
:param group: (standaard=0) een 8-bits waarde (0-255) die samen met het ``address`` wordt gebruikt bij het filteren van berichten.
Conceptueel is "address" als een huis-/kantooradres en "group" als de persoon op dat adres aan wie je het bericht wilt sturen.
:param data_rate: (standaard=``radio.RATE_1MBIT``) geeft de snelheid aan waarmee gegevensoverdracht plaatsvindt.
Kan een van de volgende constanten zijn die in de ``radio``-module zijn gedefinieerd: ``RATE_250KBIT``, ``RATE_1MBIT`` of ``RATE_2MBIT``.

If ``config`` is not called then the defaults described above are assumed."""
    ...

def reset() -> None:
    """Herstelt de instellingen naar hun standaardwaarden.

Example: ``radio.reset()``

The defaults as as per the ``config`` function above."""
    ...

def send_bytes(message: bytes) -> None:
    """Verzendt een bericht met bytes.

Example: ``radio.send_bytes(b'hello')``

:param message: De bytes die verzonden moeten worden."""
    ...

def receive_bytes() -> Optional[bytes]:
    """Ontvangt het volgende inkomende bericht in de berichtenwachtrij.

Example: ``radio.receive_bytes()``

:return: The message bytes if any, otherwise ``None``."""
    ...

def receive_bytes_into(buffer: WriteableBuffer) -> Optional[int]:
    """Kopieert het volgende inkomende bericht in de berichtenwachtrij naar een buffer.

Example: ``radio.receive_bytes_info(buffer)``

:param buffer: De doelbuffer. Het bericht wordt afgekapt als het groter is dan de buffer.
:return: ``None`` if there are no pending messages, otherwise it returns the length of the message (which might be more than the length of the buffer)."""
    ...

def send(message: str) -> None:
    """Verzendt een berichtstring.

Example: ``radio.send('hello')``

This is the equivalent of ``radio.send_bytes(bytes(message, 'utf8'))`` but with ``b'\x01\x00\x01'``
prepended to the front (to make it compatible with other platforms that target the Calliope mini).

:param message: De te verzenden string."""
    ...

def receive() -> Optional[str]:
    """Werkt exact hetzelfde als ``receive_bytes`` maar retourneert wat er verzonden is.

Example: ``radio.receive()``

Equivalent to ``str(receive_bytes(), 'utf8')`` but with a check that the the first
three bytes are ``b'\x01\x00\x01'`` (to make it compatible with other platforms that
may target the Calliope mini).

:return: The message with the prepended bytes stripped and converted to a string.

A ``ValueError`` exception is raised if conversion to string fails."""
    ...

def receive_full() -> Optional[Tuple[bytes, int, int]]:
    """Retourneert een tuple met drie waarden die het volgende inkomende bericht in de berichtenwachtrij vertegenwoordigen.

Example: ``radio.receive_full()``

If there are no pending messages then ``None`` is returned.

The three values in the tuple represent:

- the next incoming message on the message queue as bytes.
- the RSSI (signal strength): a value between 0 (strongest) and -255 (weakest) as measured in dBm.
- a microsecond timestamp: the value returned by ``time.ticks_us()`` when the message was received.

For example::

    details = radio.receive_full()
    if details:
        msg, rssi, timestamp = details

This function is useful for providing information needed for triangulation
and/or trilateration with other Calliope mini devices.

:return: ``None`` if there is no message, otherwise a tuple of length three with the bytes, strength and timestamp values."""
    ...