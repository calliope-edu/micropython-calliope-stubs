"""Gegevens loggen naar je Calliope mini V3."""
from typing import Literal, Mapping, Optional, Union, overload
MILLISECONDS = 1
"""Tijdstempelformaat in milliseconden."""
SECONDS = 10
"""Tijdstempelformaat in seconden."""
MINUTES = 600
"""Tijdstempelformaat in minuten."""
HOURS = 36000
"""Tijdstempelformaat in uren."""
DAYS = 864000
"""Tijdstempelformaat in dagen."""

def set_labels(*labels: str, timestamp: Optional[Literal[1, 10, 36000, 864000]]=SECONDS) -> None:
    """De koptekst van het logbestand instellen.

Example: ``log.set_labels('X', 'Y', 'Z', timestamp=log.MINUTES)``

Ideally this function should be called a single time, before any data is
logged, to configure the data table header once.

If a log file already exists when the program starts, or if this function
is called multiple times, it will check the labels already defined in the
log file. If this function call contains any new labels not already
present, it will generate a new header row with the additional columns.

By default the first column contains a timestamp for each row. The time
unit can be selected via the timestamp argument.

:param *labels: Een willekeurig aantal positionele argumenten, elk overeenkomend met een item in de logkop.
:param timestamp: Selecteer de tijdstemp-eenheid die automatisch als eerste kolom in elke rij wordt toegevoegd. Tijdstempelwaarden kunnen ``log.MILLISECONDS``, ``log.SECONDS``, ``log.MINUTES``, ``log.HOURS``, ``log.DAYS`` zijn of ``None`` om de tijdstempel uit te schakelen. De standaardwaarde is ``log.SECONDS``."""
    ...

@overload
def add(data_dictionary: Optional[Mapping[str, Union[str, int, float]]]) -> None:
    """Voeg een gegevensrij toe aan het logboek door een woordenboek met koppen en waarden door te geven.

Example: ``log.add({ 'temp': temperature() })``

Each call to this function adds a row to the log.

New labels not previously specified via the set_labels function, or by a
previous call to this function, will trigger a new header entry to be added
to the log with the extra labels.

Labels previously specified and not present in a call to this function will
be skipped with an empty value in the log row.

:param data_dictionary: De gegevens om te loggen als een woordenboek met een sleutel voor elke kop."""
    ...

@overload
def add(**kwargs: Union[str, int, float]) -> None:
    """Voeg een gegevensrij toe aan het logboek met behulp van sleutelwoordargumenten.

Example: ``log.add(temp=temperature())``

Each call to this function adds a row to the log.

New labels not previously specified via the set_labels function, or by a
previous call to this function, will trigger a new header entry to be added
to the log with the extra labels.

Labels previously specified and not present in a call to this function will
be skipped with an empty value in the log row."""
    ...

def delete(full=False):
    """De inhoud van het logboek verwijderen, inclusief koppen.

Example: ``log.delete()``

To add the log headers again the ``set_labels`` function should to be called after this function.

There are two erase modes; “full” completely removes the data from the physical storage,
and “fast” invalidates the data without removing it.

:param full: ``True`` kiest voor een "volledige" verwijdering en ``False`` kiest voor de "snelle" verwijdermethode."""
    ...

def set_mirroring(serial: bool):
    """Mirroring van de logboekactiviteit naar de seriële uitgang instellen.

Example: ``log.set_mirroring(True)``

Serial mirroring is disabled by default. When enabled, it will print to serial each row logged into the log file.

:param serial: ``True`` schakelt mirroring van gegevens naar de seriële uitgang in."""
    ...