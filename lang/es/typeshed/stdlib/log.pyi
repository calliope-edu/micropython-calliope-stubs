"""Registre los datos en su Calliope mini V3."""
from typing import Literal, Mapping, Optional, Union, overload
MILLISECONDS = 1
"""Formato de marca de tiempo en milisegundos."""
SECONDS = 10
"""Formato de marca de tiempo en segundos. (milliseconds)"""
MINUTES = 600
"""Formato de marca de tiempo de las actas."""
HOURS = 36000
"""Formato de marca de tiempo de horas."""
DAYS = 864000
"""Formato de marca de tiempo de días."""

def set_labels(*labels: str, timestamp: Optional[Literal[1, 10, 36000, 864000]]=SECONDS) -> None:
    """Configure el encabezado del archivo de registro.

Example: ``log.set_labels('X', 'Y', 'Z', timestamp=log.MINUTES)``

Ideally this function should be called a single time, before any data is
logged, to configure the data table header once.

If a log file already exists when the program starts, or if this function
is called multiple times, it will check the labels already defined in the
log file. If this function call contains any new labels not already
present, it will generate a new header row with the additional columns.

By default the first column contains a timestamp for each row. The time
unit can be selected via the timestamp argument.

:param *labels: Cualquier número de argumentos posicionales, cada uno correspondiente a una entrada en el encabezado del registro.
:param timestamp: Seleccione la unidad de marca de tiempo que se añadirá automáticamente como primera columna en cada fila. Los valores de marca de tiempo pueden ser ``log.MILLISECONDS``, ``log.SECONDS``, ``log.MINUTES``, ``log.HOURS``, ``log.DAYS`` o ``None`` para desactivar la marca de tiempo. El valor predeterminado es ``log.SECONDS``."""
    ...

@overload
def add(data_dictionary: Optional[Mapping[str, Union[str, int, float]]]) -> None:
    """Añade una fila de datos al registro pasando un diccionario de encabezados y valores.

Example: ``log.add({ 'temp': temperature() })``

Each call to this function adds a row to the log.

New labels not previously specified via the set_labels function, or by a
previous call to this function, will trigger a new header entry to be added
to the log with the extra labels.

Labels previously specified and not present in a call to this function will
be skipped with an empty value in the log row.

:param data_dictionary: Los datos que se registrarán como un diccionario con una clave para cada encabezado."""
    ...

@overload
def add(**kwargs: Union[str, int, float]) -> None:
    """Añade una fila de datos al registro utilizando argumentos clave.

Example: ``log.add(temp=temperature())``

Each call to this function adds a row to the log.

New labels not previously specified via the set_labels function, or by a
previous call to this function, will trigger a new header entry to be added
to the log with the extra labels.

Labels previously specified and not present in a call to this function will
be skipped with an empty value in the log row."""
    ...

def delete(full=False):
    """Elimina el contenido del registro, incluidos los encabezados.

Example: ``log.delete()``

To add the log headers again the ``set_labels`` function should to be called after this function.

There are two erase modes; “full” completely removes the data from the physical storage,
and “fast” invalidates the data without removing it.

:param full: ``True`` selecciona un borrado «completo» y ``False`` selecciona el método de borrado «rápido»."""
    ...

def set_mirroring(serial: bool):
    """Configure el reflejo de la actividad de registro de datos en la salida serie.

Example: ``log.set_mirroring(True)``

Serial mirroring is disabled by default. When enabled, it will print to serial each row logged into the log file.

:param serial: ``True`` permite reflejar los datos en la salida serie."""
    ...