"""Met apparaten communiceren via de seriële perifere interface (SPI)-bus."""
from _typeshed import ReadableBuffer, WriteableBuffer
from ..calliope import pin13, pin14, pin15, MicroBitDigitalPin

def init(baudrate: int=1000000, bits: int=8, mode: int=0, sclk: MicroBitDigitalPin=pin13, mosi: MicroBitDigitalPin=pin15, miso: MicroBitDigitalPin=pin14) -> None:
    """SPI-communicatie initialiseren.

Example: ``spi.init()``

For correct communication, the parameters have to be the same on both communicating devices.

:param baudrate: De communicatiesnelheid.
:param bits: De breedte in bits van elke overdracht. Momenteel wordt alleen ``bits=8`` ondersteund. Dit kan in de toekomst veranderen.
:param mode: Bepaalt de combinatie van klokpolarisatie en -fase - `zie online tabel <https://calliope.cc/programmieren/editoren/python/python-api#spiinit>`_.
:param sclk: sclk-pin (standaard 13)
:param mosi: mosi-pin (standaard 15)
:param miso: miso-pin (standaard 14)"""
    ...

def read(nbytes: int) -> bytes:
    """Bytes lezen.

Example: ``spi.read(64)``

:param nbytes: Maximum aantal bytes om te lezen.
:return: The bytes read."""
    ...

def write(buffer: ReadableBuffer) -> None:
    """Bytes naar de bus schrijven.

Example: ``spi.write(bytes([1, 2, 3]))``

:param buffer: Een buffer waaruit gegevens worden gelezen."""
    ...

def write_readinto(out: WriteableBuffer, in_: ReadableBuffer) -> None:
    """De ``out``-buffer naar de bus schrijven en het antwoord in de ``in_``-buffer lezen.

Example: ``spi.write_readinto(out_buffer, in_buffer)``

The length of the buffers should be the same. The buffers can be the same object.

:param out: De buffer om het antwoord in te schrijven.
:param in_: De buffer om gegevens uit te lezen."""
    ...