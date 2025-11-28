"""Comuníquese con un dispositivo mediante una interfaz serie."""
from _typeshed import WriteableBuffer
from ..calliope import MicroBitDigitalPin
from typing import Optional, Union
ODD: int
"""Paridad impar"""
EVEN: int
"""Paridad par"""

def init(baudrate: int=9600, bits: int=8, parity: Optional[int]=None, stop: int=1, tx: Optional[MicroBitDigitalPin]=None, rx: Optional[MicroBitDigitalPin]=None) -> None:
    """Inicializar la comunicación serie.

Example: ``uart.init(115200, tx=pin0, rx=pin1)``

:param baudrate: La velocidad de la comunicación.
:param bits: El tamaño de los bytes que se transmiten. Calliope mini solo admite 8.
:param parity: Cómo se comprueba la paridad, ``None``, ``uart.ODD`` o ``uart.EVEN``.
:param stop: El número de bits de parada debe ser 1 para Calliope mini.
:param tx: Pasador transmisor.
:param rx: Recibiendo pin.

Initializing the UART on external pins will cause the Python console on
USB to become unaccessible, as it uses the same hardware. To bring the
console back you must reinitialize the UART without passing anything for
``tx`` or ``rx`` (or passing ``None`` to these arguments).  This means
that calling ``uart.init(115200)`` is enough to restore the Python console.

For more details see `the online documentation <https://microbit-micropython.readthedocs.io/en/v2-docs/uart.html>`_."""
    ...

def any() -> bool:
    """Comprueba si hay datos en espera.

Example: ``uart.any()``

:return: ``True`` if any data is waiting, else ``False``."""
    ...

def read(nbytes: Optional[int]=None) -> Optional[bytes]:
    """Leer bytes.

Example: ``uart.read()``

:param nbytes: Si se especifica ``nbytes``, leer como máximo ese número de bytes; de lo contrario, leer tantos bytes como sea posible.
:return: A bytes object or ``None`` on timeout"""
    ...

def readinto(buf: WriteableBuffer, nbytes: Optional[int]=None) -> Optional[int]:
    """Lee bytes en ``buf``.

Example: ``uart.readinto(input_buffer)``

:param buf: El búfer en el que escribir.
:param nbytes: Si se especifica ``nbytes``, se leerán como máximo ese número de bytes; de lo contrario, se leerán ``len(buf)`` bytes.
:return: number of bytes read and stored into ``buf`` or ``None`` on timeout."""
    ...

def readline() -> Optional[bytes]:
    """Lee una línea, terminando en un carácter de nueva línea.

Example: ``uart.readline()``

:return: The line read or ``None`` on timeout. The newline character is included in the returned bytes."""
    ...

def write(buf: Union[bytes, str]) -> Optional[int]:
    """Escribir un búfer en el bus.

Example: ``uart.write('hello world')``

:param buf: Un objeto bytes o una cadena.
:return: The number of bytes written, or ``None`` on timeout.

Examples::

    uart.write('hello world')
    uart.write(b'hello world')
    uart.write(bytes([1, 2, 3]))"""
    ...