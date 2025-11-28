"""Comuníquese entre Calliope minis con la radio integrada."""
from _typeshed import WriteableBuffer
from typing import Optional, Tuple
RATE_1MBIT: int
"""Constante utilizada para indicar un rendimiento de 1 MBit por segundo."""
RATE_2MBIT: int
"""Constante utilizada para indicar un rendimiento de 2 MBit por segundo."""

def on() -> None:
    """Enciende la radio.

Example: ``radio.on()``

This needs to be explicitly called since the radio draws power and takes
up memory that you may otherwise need."""
    ...

def off() -> None:
    """Apaga la radio, ahorrando energía y memoria.

Example: ``radio.off()``"""
    ...

def config(length: int=32, queue: int=3, channel: int=7, power: int=6, address: int=1969383796, group: int=0, data_rate: int=RATE_1MBIT) -> None:
    """Configura la radio.

Example: ``radio.config(group=42)``

The default configuration is suitable for most use.

:param length: (por defecto=32) define la longitud máxima, en bytes, de un mensaje enviado a través de la radio.
Puede tener una longitud máxima de 251 bytes (254 - 3 bytes para S0, LENGTH y preámbulo S1).
:param queue: (predeterminado=3) especifica el número de mensajes que se pueden almacenar en la cola de mensajes entrantes.
Si no hay espacio disponible en la cola para mensajes entrantes, el mensaje entrante se descarta.
:param channel: (por defecto=7) un valor entero entre 0 y 83 (inclusive) que define un «canal» arbitrario al que sintoniza la radio.
Los mensajes se enviarán a través de este canal y solo los mensajes recibidos a través de este canal se colocarán en la cola de mensajes entrantes. Cada paso tiene un ancho de 1 MHz, basado en 2400 MHz.
:param power: (por defecto=6) es un valor entero comprendido entre 0 y 7 (ambos inclusive) que indica la intensidad de la señal utilizada al transmitir un mensaje.
Cuanto mayor sea el valor, más potente será la señal, pero mayor será el consumo de energía del dispositivo. La numeración se traduce en posiciones en la siguiente lista de valores dBm (decibelios milivatios): -30, -20, -16, -12, -8, -4, 0, 4.
:param address: (predeterminado=0x75626974) un nombre arbitrario, expresado como una dirección de 32 bits, que se utiliza para filtrar los paquetes entrantes a nivel de hardware, conservando solo aquellos que coinciden con la dirección que usted establezca.
El valor predeterminado utilizado por otras plataformas relacionadas con Calliope mini es la configuración predeterminada que se utiliza aquí.
:param group: (predeterminado=0) un valor de 8 bits (0-255) que se utiliza con ``address`` al filtrar mensajes.
Conceptualmente, «address» es como la dirección de una casa u oficina, y «group» es como la persona a la que quieres enviar tu mensaje en esa dirección.
:param data_rate: (por defecto=``radio.RATE_1MBIT``) indica la velocidad a la que se transmiten los datos.
Puede ser una de las siguientes constantes definidas en el módulo ``radio``: ``RATE_250KBIT``, ``RATE_1MBIT`` o ``RATE_2MBIT``.

If ``config`` is not called then the defaults described above are assumed."""
    ...

def reset() -> None:
    """Restablecer los ajustes a sus valores predeterminados.

Example: ``radio.reset()``

The defaults as as per the ``config`` function above."""
    ...

def send_bytes(message: bytes) -> None:
    """Envía un mensaje que contiene bytes.

Example: ``radio.send_bytes(b'hello')``

:param message: Los bytes que se van a enviar."""
    ...

def receive_bytes() -> Optional[bytes]:
    """Recibe el siguiente mensaje entrante en la cola de mensajes. (recibir bytes)

Example: ``radio.receive_bytes()``

:return: The message bytes if any, otherwise ``None``."""
    ...

def receive_bytes_into(buffer: WriteableBuffer) -> Optional[int]:
    """Copie el siguiente mensaje entrante de la cola de mensajes en un búfer. (recibir bytes en)

Example: ``radio.receive_bytes_info(buffer)``

:param buffer: El búfer de destino. El mensaje se trunca si es más grande que el búfer.
:return: ``None`` if there are no pending messages, otherwise it returns the length of the message (which might be more than the length of the buffer)."""
    ...

def send(message: str) -> None:
    """Envía una cadena de mensaje.

Example: ``radio.send('hello')``

This is the equivalent of ``radio.send_bytes(bytes(message, 'utf8'))`` but with ``b'\x01\x00\x01'``
prepended to the front (to make it compatible with other platforms that target the Calliope mini).

:param message: La cadena que se va a enviar."""
    ...

def receive() -> Optional[str]:
    """Funciona exactamente igual que ``receive_bytes``, pero devuelve todo lo que se haya enviado.

Example: ``radio.receive()``

Equivalent to ``str(receive_bytes(), 'utf8')`` but with a check that the the first
three bytes are ``b'\x01\x00\x01'`` (to make it compatible with other platforms that
may target the Calliope mini).

:return: The message with the prepended bytes stripped and converted to a string.

A ``ValueError`` exception is raised if conversion to string fails."""
    ...

def receive_full() -> Optional[Tuple[bytes, int, int]]:
    """Devuelve una tupla que contiene tres valores que representan el siguiente mensaje entrante en la cola de mensajes.

Example: ``radio.receive_full()``

If there are no pending messages then ``None`` is returned.

The three values in the tuple represent:

- the next incoming message on the message queue as bytes.
- the RSSI (signal strength): a value between 0 (strongest) and -255 (weakest) as measured in dBm.
- a microsecond timestamp: the value returned by ``time.ticks_us()`` when the message was received.

For example::

    details = radio.receive_full()
    if details:
        msg, rssi, timestamp = details

This function is useful for providing information needed for triangulation
and/or trilateration with other Calliope mini devices.

:return: ``None`` if there is no message, otherwise a tuple of length three with the bytes, strength and timestamp values."""
    ...