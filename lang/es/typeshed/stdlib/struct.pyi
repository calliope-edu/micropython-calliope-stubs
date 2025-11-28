"""Empaquetar y desempaquetar tipos de datos primitivos."""
from _typeshed import ReadableBuffer, WriteableBuffer
from typing import Any, Tuple, Union

def calcsize(fmt: str) -> int:
    """Obtener el número de bytes necesarios para almacenar el ``fmt`` dado.

Example: ``struct.calcsize('hf')``

:param fmt: Una cadena de formato.
:return The number of bytes needed to store such a value."""
    ...

def pack(fmt: str, v1: Any, *vn: Any) -> bytes:
    """Empaqueta los valores según una cadena de formato.

Example: ``struct.pack('hf', 1, 3.1415)``

:param fmt: La cadena de formato.
:param v1: El primer valor.
:param *vn: Los valores restantes.
:return A bytes object encoding the values."""
    ...

def pack_into(fmt: str, buffer: WriteableBuffer, offset: int, v1: Any, *vn: Any) -> None:
    """Empaqueta los valores según una cadena de formato.

Example: ``struct.pack_info('hf', buffer, 1, 3.1415)``

:param fmt: La cadena de formato.
:param buffer: El búfer de destino en el que se va a escribir.
:param offset: El desplazamiento en el búfer. Puede ser negativo para contar desde el final del búfer.
:param v1: El primer valor.
:param *vn: Los valores restantes."""
    ...

def unpack(fmt: str, data: ReadableBuffer) -> Tuple[Any, ...]:
    """Descomprimir datos según una cadena de formato.

Example: ``v1, v2 = struct.unpack('hf', buffer)``

:param fmt: La cadena de formato.
:param data: Los datos.
:return: A tuple of the unpacked values."""
    ...

def unpack_from(fmt: str, buffer: ReadableBuffer, offset: int=0) -> Tuple:
    """Desempaquetar datos de un búfer según una cadena de formato.

Example: ``v1, v2 = struct.unpack_from('hf', buffer)``

:param fmt: La cadena de formato.
:param buffer: El búfer fuente desde el que leer.
:param offset: El desplazamiento en el búfer. Puede ser negativo para contar desde el final del búfer.
:return: A tuple of the unpacked values."""
    ...