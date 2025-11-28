"""Communiquer avec les périphériques en utilisant le protocole de bus I²C."""
from _typeshed import ReadableBuffer
from ..calliope import MicroBitDigitalPin, pin19, pin20
from typing import List

def init(freq: int=100000, sda: MicroBitDigitalPin=pin20, scl: MicroBitDigitalPin=pin19) -> None:
    """Réinitialiser un périphérique.

Example: ``i2c.init()``

:param freq: fréquence d'horloge
:param sda: ``sda`` pin (par défaut  20)
:param scl: ``scl`` pin (par défaut 19)

On a Calliope mini V1,V2 board, changing the I²C pins from defaults will make
the accelerometer and compass stop working, as they are connected
internally to those pins. This warning does not apply to the **V3**
revision of the Calliope mini as this has `separate I²C lines <https://tech.calliope.org/hardware/i2c/>`_
for the motion sensors and the edge connector."""
    ...

def scan() -> List[int]:
    """Recherchez les périphériques dans le bus.

Example: ``i2c.scan()``

:return: A list of 7-bit addresses corresponding to those devices that responded to the scan."""
    ...

def read(addr: int, n: int, repeat: bool=False) -> bytes:
    """Lire les octets d'un périphérique.

Example: ``i2c.read(0x50, 64)``

:param addr: L'adresse 7 bits du périphérique
:param n: Nombre d'octets à lire
:param repeat: Si ``True``, aucun bit d'arrêt ne sera envoyé.
:return: The bytes read"""
    ...

def write(addr: int, buf: ReadableBuffer, repeat: bool=False) -> None:
    """Écrire des octets sur un périphérique.

Example: ``i2c.write(0x50, bytes([1, 2, 3]))``

:param addr: L'adresse 7 bits du périphérique
:param buf: Tampon contenant les octets à écrire
:param repeat: Si ``True``, aucun bit d'arrêt ne sera envoyé."""
    ...