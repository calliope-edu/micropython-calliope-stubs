"""Utilidades de bajo nivel."""
from typing import Any
from .calliope import MicroBitDigitalPin

def unique_id() -> bytes:
    """Obtener una cadena de bytes con un identificador único de una placa.

Example: ``machine.unique_id()``

:return: An identifier that varies from one board instance to another."""
    ...

def reset() -> None:
    """Reinicie el dispositivo de forma similar a como se pulsa el botón RESET externo.

Example: ``machine.reset()``"""
    ...

def freq() -> int:
    """Obtenga la frecuencia de la CPU en hercios.

Example: ``machine.freq()``

:return: The CPU frequency."""
    ...

def disable_irq() -> Any:
    """Disable interrupt requests.

Example: ``interrupt_state = machine.disable_irq()``

:return: the previous IRQ state which should be considered an opaque value

The return value should be passed to the ``enable_irq`` function to restore
interrupts to their original state."""
    ...

def enable_irq(state: Any) -> None:
    """Reactivar las solicitudes de interrupción.

Example: ``machine.enable_irq(interrupt_state)``

:param state: El valor devuelto por la última llamada a la función ``disable_irq``."""
    ...

def time_pulse_us(pin: MicroBitDigitalPin, pulse_level: int, timeout_us: int=1000000) -> int:
    """Mida el tiempo de un pulso en un pin.

Example: ``time_pulse_us(pin0, 1)``

If the current input value of the pin is different to ``pulse_level``, the
function first waits until the pin input becomes equal to
``pulse_level``, then times the duration that the pin is equal to
``pulse_level``. If the pin is already equal to ``pulse_level`` then timing
starts straight away.

:param pin: El pin que se debe utilizar
:param pulse_level: 0 para sincronizar un pulso bajo o 1 para sincronizar un pulso alto
:param timeout_us: Un tiempo de espera de microsegundos
:return: The duration of the pulse in microseconds, or -1 for a timeout waiting for the level to match ``pulse_level``, or -2 on timeout waiting for the pulse to end"""
    ...

class mem:
    """La clase para las vistas de memoria ``mem8``, ``mem16`` y ``mem32``."""

    def __getitem__(self, address: int) -> int:
        """Acceder a un valor de la memoria.

:param address: La dirección de memoria.
:return: The value at that address as an integer."""
        ...

    def __setitem__(self, address: int, value: int) -> None:
        """Establece un valor en la dirección dada.

:param address: La dirección de memoria.
:param value: El valor entero que se va a establecer."""
        ...
mem8: mem
"""Vista de la memoria en 8 bits (bytes)."""
mem16: mem
"""Vista de memoria de 16 bits."""
mem32: mem
"""Vista de memoria de 32 bits."""