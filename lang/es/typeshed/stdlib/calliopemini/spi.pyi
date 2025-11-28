"""Comuníquese con dispositivos utilizando el bus de interfaz periférica serie (SPI)."""
from _typeshed import ReadableBuffer, WriteableBuffer
from ..calliope import pin13, pin14, pin15, MicroBitDigitalPin

def init(baudrate: int=1000000, bits: int=8, mode: int=0, sclk: MicroBitDigitalPin=pin13, mosi: MicroBitDigitalPin=pin15, miso: MicroBitDigitalPin=pin14) -> None:
    """Inicializar la comunicación SPI.

Example: ``spi.init()``

For correct communication, the parameters have to be the same on both communicating devices.

:param baudrate: La velocidad de la comunicación.
:param bits: El ancho en bits de cada transferencia. Actualmente solo se admite ``bits=8``. Sin embargo, esto puede cambiar en el futuro.
:param mode: Determines the combination of clock polarity and phase - `see online table <https://calliope.cc/programmieren/editoren/python/python-api#spiinit>`_.
:param sclk: sclk pin (predeterminado 13)
:param mosi: mosi pin (predeterminado 15)
:param miso: miso pin (predeterminado 14)"""
    ...

def read(nbytes: int) -> bytes:
    """Leer bytes.

Example: ``spi.read(64)``

:param nbytes: Número máximo de bytes a leer.
:return: The bytes read."""
    ...

def write(buffer: ReadableBuffer) -> None:
    """Escribir bytes en el bus.

Example: ``spi.write(bytes([1, 2, 3]))``

:param buffer: Un búfer desde el que leer datos."""
    ...

def write_readinto(out: WriteableBuffer, in_: ReadableBuffer) -> None:
    """Escribe el búfer ``out`` en el bus y lee cualquier respuesta en el búfer ``in_``.

Example: ``spi.write_readinto(out_buffer, in_buffer)``

The length of the buffers should be the same. The buffers can be the same object.

:param out: El búfer en el que se escribirá cualquier respuesta.
:param in_: El búfer desde el que leer los datos."""
    ...