"""Acceder al sistema de archivos."""
from typing import Tuple
from typing import List

def listdir() -> List[str]:
    """Listar archivos.

Example: ``os.listdir()``

:return: A list of the names of all the files contained within the local
persistent on-device file system."""
    ...

def remove(filename: str) -> None:
    """Eliminar (borrar) un archivo.

Example: ``os.remove('data.txt')``

:param filename: El archivo que se va a eliminar.

If the file does not exist an ``OSError`` exception will occur."""
    ...

def size(filename: str) -> int:
    """Devuelve el tamaño de un archivo.

Example: ``os.size('data.txt')``

:param filename: El archivo
:return: The size in bytes.

If the file does not exist an ``OSError`` exception will occur."""

class uname_result(Tuple[str, str, str, str, str]):
    """Resultado de ``os.uname()``"""
    sysname: str
    """Nombre del sistema operativo."""
    nodename: str
    """Nombre de la máquina en la red (definido por la implementación)."""
    release: str
    """Lanzamiento del sistema operativo."""
    version: str
    """Versión del sistema operativo."""
    machine: str
    """Identificador de hardware."""

def uname() -> uname_result:
    """Devuelve información que identifica el sistema operativo actual.

Example: ``os.uname()``

The return value is an object with five attributes:

- ``sysname`` - operating system name
- ``nodename`` - name of machine on network (implementation-defined)
- ``release`` - operating system release
- ``version`` - operating system version
- ``machine`` - hardware identifier

There is no underlying operating system in MicroPython. As a result the
information returned by the ``uname`` function is mostly useful for
versioning details."""
    ...