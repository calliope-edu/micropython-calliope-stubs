"""Laagniveau-hulpprogramma's."""
from typing import Any
from .calliope import MicroBitDigitalPin

def unique_id() -> bytes:
    """Een byte-tekenreeks met een unieke identificatie van een bord ophalen.

Example: ``machine.unique_id()``

:return: An identifier that varies from one board instance to another."""
    ...

def reset() -> None:
    """Het apparaat resetten op een manier die vergelijkbaar is met het indrukken van de externe RESET-knop.

Example: ``machine.reset()``"""
    ...

def freq() -> int:
    """De CPU-frequentie in hertz ophalen.

Example: ``machine.freq()``

:return: The CPU frequency."""
    ...

def disable_irq() -> Any:
    """Interruptverzoeken uitschakelen.

Example: ``interrupt_state = machine.disable_irq()``

:return: the previous IRQ state which should be considered an opaque value

The return value should be passed to the ``enable_irq`` function to restore
interrupts to their original state."""
    ...

def enable_irq(state: Any) -> None:
    """Interruptverzoeken opnieuw inschakelen.

Example: ``machine.enable_irq(interrupt_state)``

:param state: De waarde die werd teruggegeven door de meest recente aanroep van de functie ``disable_irq``."""
    ...

def time_pulse_us(pin: MicroBitDigitalPin, pulse_level: int, timeout_us: int=1000000) -> int:
    """De tijd van een puls op een pin meten.

Example: ``time_pulse_us(pin0, 1)``

If the current input value of the pin is different to ``pulse_level``, the
function first waits until the pin input becomes equal to
``pulse_level``, then times the duration that the pin is equal to
``pulse_level``. If the pin is already equal to ``pulse_level`` then timing
starts straight away.

:param pin: De te gebruiken pin
:param pulse_level: 0 om een lage puls te meten of 1 om een hoge puls te meten
:param timeout_us: Een microseconde-time-out
:return: The duration of the pulse in microseconds, or -1 for a timeout waiting for the level to match ``pulse_level``, or -2 on timeout waiting for the pulse to end"""
    ...

class mem:
    """De klasse voor de ``mem8``, ``mem16`` en ``mem32`` geheugenweergaven."""

    def __getitem__(self, address: int) -> int:
        """Toegang tot een waarde uit het geheugen.

:param address: Het geheugenadres.
:return: The value at that address as an integer."""
        ...

    def __setitem__(self, address: int, value: int) -> None:
        """Een waarde instellen op het opgegeven adres.

:param address: Het geheugenadres.
:param value: De gehele waarde die moet worden ingesteld."""
        ...
mem8: mem
"""8-bits (byte) weergave van het geheugen."""
mem16: mem
"""16-bits weergave van het geheugen."""
mem32: mem
"""32-bits weergave van het geheugen."""