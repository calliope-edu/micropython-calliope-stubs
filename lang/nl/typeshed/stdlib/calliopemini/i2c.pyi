"""Communiceer met apparaten via het I²C-busprotocol."""
from _typeshed import ReadableBuffer
from ..calliope import MicroBitDigitalPin, pin19, pin20
from typing import List

def init(freq: int=100000, sda: MicroBitDigitalPin=pin20, scl: MicroBitDigitalPin=pin19) -> None:
    """Herinitialiseer een periferieapparaat.

Example: ``i2c.init()``

:param freq: (frequentie) kloksnelheid
:param sda: ``sda`` pin (standaard 20)
:param scl: ``scl``-pin (standaard 19)

On a Calliope mini V1,V2 board, changing the I²C pins from defaults will make
the accelerometer and compass stop working, as they are connected
internally to those pins. This warning does not apply to the **V3**
revision of the Calliope mini as this has `separate I²C lines <https://tech.calliope.org/hardware/i2c/>`_
for the motion sensors and the edge connector."""
    ...

def scan() -> List[int]:
    """De bus scannen op apparaten.

Example: ``i2c.scan()``

:return: A list of 7-bit addresses corresponding to those devices that responded to the scan."""
    ...

def read(addr: int, n: int, repeat: bool=False) -> bytes:
    """Bytes van een apparaat lezen.

Example: ``i2c.read(0x50, 64)``

:param addr: Het 7-bits adres van het apparaat
:param n: Het aantal bytes om te lezen
:param repeat: Als ``True``, wordt er geen stopbit verzonden
:return: The bytes read"""
    ...

def write(addr: int, buf: ReadableBuffer, repeat: bool=False) -> None:
    """Bytes naar een apparaat schrijven.

Example: ``i2c.write(0x50, bytes([1, 2, 3]))``

:param addr: Het 7-bits adres van het apparaat
:param buf: Een buffer met de te schrijven bytes
:param repeat: Als ``True``, wordt er geen stopbit verzonden"""
    ...