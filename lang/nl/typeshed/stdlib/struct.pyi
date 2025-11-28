"""Inpakken en uitpakken van primitieve datatypen."""
from _typeshed import ReadableBuffer, WriteableBuffer
from typing import Any, Tuple, Union

def calcsize(fmt: str) -> int:
    """Verkrijg het aantal bytes dat nodig is om de opgegeven ``fmt`` op te slaan.

Example: ``struct.calcsize('hf')``

:param fmt: Een opmaakstring.
:return The number of bytes needed to store such a value."""
    ...

def pack(fmt: str, v1: Any, *vn: Any) -> bytes:
    """Waarden inpakken volgens een opmaakstring.

Example: ``struct.pack('hf', 1, 3.1415)``

:param fmt: De opmaakstring.
:param v1: De eerste waarde.
:param *vn: De resterende waarden.
:return A bytes object encoding the values."""
    ...

def pack_into(fmt: str, buffer: WriteableBuffer, offset: int, v1: Any, *vn: Any) -> None:
    """Waarden inpakken volgens een opmaakstring.

Example: ``struct.pack_info('hf', buffer, 1, 3.1415)``

:param fmt: De opmaakstring.
:param buffer: De doelbuffer om in te schrijven.
:param offset: De offset in de buffer. Mag negatief zijn om vanaf het einde van de buffer te tellen.
:param v1: De eerste waarde.
:param *vn: De resterende waarden."""
    ...

def unpack(fmt: str, data: ReadableBuffer) -> Tuple[Any, ...]:
    """Pak gegevens uit volgens een opmaakstring.

Example: ``v1, v2 = struct.unpack('hf', buffer)``

:param fmt: De opmaakstring.
:param data: De gegevens.
:return: A tuple of the unpacked values."""
    ...

def unpack_from(fmt: str, buffer: ReadableBuffer, offset: int=0) -> Tuple:
    """Pak gegevens uit een buffer volgens een opmaakstring.

Example: ``v1, v2 = struct.unpack_from('hf', buffer)``

:param fmt: De opmaakstring.
:param buffer: De bronbuffer om uit te lezen.
:param offset: De offset in de buffer. Mag negatief zijn om vanaf het einde van de buffer te tellen.
:return: A tuple of the unpacked values."""
    ...