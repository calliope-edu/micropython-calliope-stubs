"""Mida el tiempo y añada retrasos a los programas."""
from typing import Union

def sleep(seconds: Union[int, float]) -> None:
    """Retrasar unos segundos.

Example: ``time.sleep(1)``

:param seconds: El número de segundos durante los que permanecerá inactivo.
Utilice un número de coma flotante para permanecer inactivo durante un número fraccionario de segundos."""
    ...

def sleep_ms(ms: int) -> None:
    """Retraso durante un número determinado de milisegundos.

Example: ``time.sleep_ms(1_000_000)``

:param ms: El número de milisegundos de retraso (>= 0)."""
    ...

def sleep_us(us: int) -> None:
    """Retraso durante un número determinado de microsegundos.

Example: ``time.sleep_us(1000)``

:param us: El número de microsegundos de retraso (>= 0)."""
    ...

def ticks_ms() -> int:
    """Obtener un contador creciente en milisegundos con un punto de referencia arbitrario,
que se reinicia después de alcanzar un valor determinado.

Example: ``time.ticks_ms()``

:return: The counter value in milliseconds."""
    ...

def ticks_us() -> int:
    """Obtenga un contador creciente de microsegundos con un punto de referencia arbitrario,
que se reinicia después de alcanzar un valor determinado.

Example: ``time.ticks_us()``

:return: The counter value in microseconds."""
    ...

def ticks_add(ticks: int, delta: int) -> int:
    """Compensa el valor de los ticks en un número determinado, que puede ser positivo o
negativo.

Example: ``time.ticks_add(time.ticks_ms(), 200)``

Given a ticks value, this function allows to calculate ticks
value delta ticks before or after it, following modular-arithmetic
definition of tick values.

:param ticks: El valor de una garrapata
:param delta: Un desplazamiento entero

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
    """Mide la diferencia entre los valores devueltos por
``time.ticks_ms()`` o ``ticks_us()``, como un valor con signo
que puede dar la vuelta.

Example: ``time.ticks_diff(scheduled_time, now)``

:param ticks1: El valor que se debe restar de
:param ticks2: El valor a restar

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