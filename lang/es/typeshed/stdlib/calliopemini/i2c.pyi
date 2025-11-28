"""Comuníquese con dispositivos utilizando el protocolo de bus I²C."""
from _typeshed import ReadableBuffer
from ..calliope import MicroBitDigitalPin, pin19, pin20
from typing import List

def init(freq: int=100000, sda: MicroBitDigitalPin=pin20, scl: MicroBitDigitalPin=pin19) -> None:
    """Reinicializar un periférico.

Example: ``i2c.init()``

:param freq: clock frequency
:param sda: ``sda`` pin (default 20)
:param scl: ``scl`` pin (default 19)

On a Calliope mini V1,V2 board, changing the I²C pins from defaults will make
the accelerometer and compass stop working, as they are connected
internally to those pins. This warning does not apply to the **V3**
revision of the Calliope mini as this has `separate I²C lines <https://tech.calliope.org/hardware/i2c/>`_
for the motion sensors and the edge connector."""
    ...

def scan() -> List[int]:
    """Busca dispositivos en el bus.

Example: ``i2c.scan()``

:return: A list of 7-bit addresses corresponding to those devices that responded to the scan."""
    ...

def read(addr: int, n: int, repeat: bool=False) -> bytes:
    """Leer bytes de un dispositivo...

Example: ``i2c.read(0x50, 64)``

:param addr: La dirección de 7 bits del dispositivo
:param n: El número de bytes que se van a leer.
:param repeat: Si ``True``, no se enviará ningún bit de parada
:return: The bytes read"""
    ...

def write(addr: int, buf: ReadableBuffer, repeat: bool=False) -> None:
    """Escribir bytes en un dispositivo.

Example: ``i2c.write(0x50, bytes([1, 2, 3]))``

:param addr: La dirección de 7 bits del dispositivo
:param buf: Un búfer que contiene los bytes que se van a escribir.
:param repeat: Si ``True``, no se enviará ningún bit de parada"""
    ...