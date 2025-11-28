"""Meet tijd en voeg vertragingen toe aan programma's."""
from typing import Union

def sleep(seconds: Union[int, float]) -> None:
    """Vertraging van een aantal seconden.

Example: ``time.sleep(1)``

:param seconds: Het aantal seconden om te wachten.
Gebruik een kommagetal om een fractie van een seconde te wachten."""
    ...

def sleep_ms(ms: int) -> None:
    """Vertraging van het opgegeven aantal milliseconden.

Example: ``time.sleep_ms(1_000_000)``

:param ms: Het aantal milliseconden vertraging (>= 0)."""
    ...

def sleep_us(us: int) -> None:
    """Vertraging van het opgegeven aantal microseconden.

Example: ``time.sleep_us(1000)``

:param us: Het aantal microseconden vertraging (>= 0)."""
    ...

def ticks_ms() -> int:
    """Verkrijg een oplopende milliseconden-teller met een willekeurig referentiepunt, die na een bepaalde waarde terug naar nul springt.

Example: ``time.ticks_ms()``

:return: The counter value in milliseconds."""
    ...

def ticks_us() -> int:
    """Verkrijg een oplopende microseconden-teller met een willekeurig referentiepunt, die na een bepaalde waarde terug naar nul springt.

Example: ``time.ticks_us()``

:return: The counter value in microseconds."""
    ...

def ticks_add(ticks: int, delta: int) -> int:
    """Verhoog of verlaag de ticks-waarde met een opgegeven aantal, dat positief of negatief kan zijn.

Example: ``time.ticks_add(time.ticks_ms(), 200)``

Given a ticks value, this function allows to calculate ticks
value delta ticks before or after it, following modular-arithmetic
definition of tick values.

:param ticks: Een ticks-waarde
:param delta: Een geheel getal als offset

Example::

    # Find out what ticks value there was 100ms ago
    print(ticks_add(time.ticks_ms(), -100))

    # Calculate deadline for operation and test for it
    deadline = ticks_add(time.ticks_ms(), 200)
    while ticks_diff(deadline, time.ticks_ms()) > 0:
        do_a_little_of_something()

    # Find out TICKS_MAX used by this port
    print(ticks_add(0, -1))"""
    ...

def ticks_diff(ticks1: int, ticks2: int) -> int:
    """Meet het verschil in ticks tussen waarden die worden geretourneerd door ``time.ticks_ms()`` of ``ticks_us()``, als een ondertekend getal dat kan overlopen.

Example: ``time.ticks_diff(scheduled_time, now)``

:param ticks1: De waarde waarvan wordt afgetrokken
:param ticks2: De waarde die wordt afgetrokken

The argument order is the same as for subtraction operator,
``ticks_diff(ticks1, ticks2)`` has the same meaning as ``ticks1 - ticks2``.

``ticks_diff()`` is designed to accommodate various usage
patterns, among them:

Polling with timeout. In this case, the order of events is known, and you
will deal only with positive results of :func:`time.ticks_diff()`::

    # Wait for GPIO pin to be asserted, but at most 500us
    start = time.ticks_us()
    while pin.value() == 0:
        if time.ticks_diff(time.ticks_us(), start) > 500:
            raise TimeoutError


Scheduling events. In this case, :func:`time.ticks_diff()` result may be
negative if an event is overdue::

    # This code snippet is not optimized
    now = time.ticks_ms()
    scheduled_time = task.scheduled_time()
    if ticks_diff(scheduled_time, now) > 0:
        print("Too early, let's nap")
        sleep_ms(ticks_diff(scheduled_time, now))
        task.run()
    elif ticks_diff(scheduled_time, now) == 0:
        print("Right at time!")
        task.run()
    elif ticks_diff(scheduled_time, now) < 0:
        print("Oops, running late, tell task to run faster!")
        task.run(run_faster=True)"""
    ...