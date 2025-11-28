"""Reageer op geluid met de ingebouwde microfoon (alleen V3)."""
from typing import Optional, Tuple
from ..calliope import SoundEvent

def current_event() -> Optional[SoundEvent]:
    """Het laatst geregistreerde geluidsgebeurtenis ophalen.

Example: ``microphone.current_event()``

:return: The event, ``SoundEvent('loud')`` or ``SoundEvent('quiet')``."""
    ...

def was_event(event: SoundEvent) -> bool:
    """Controleren of er sinds de laatste aanroep minstens één keer geluid is waargenomen.

Example: ``microphone.was_event(SoundEvent.LOUD)``

This call clears the sound history before returning.

:param event: De gebeurtenis om te controleren, zoals ``SoundEvent.LOUD`` of ``SoundEvent.QUIET``
:return: ``True`` if sound was heard at least once since the last call, otherwise ``False``."""
    ...

def is_event(event: SoundEvent) -> bool:
    """De meest recent gedetecteerde geluidsgebeurtenis controleren.

Example: ``microphone.is_event(SoundEvent.LOUD)``

This call does not clear the sound event history.

:param event: De gebeurtenis om te controleren, zoals ``SoundEvent.LOUD`` of ``SoundEvent.QUIET``
:return: ``True`` if sound was the most recent heard, ``False`` otherwise."""
    ...

def get_events() -> Tuple[SoundEvent, ...]:
    """De geluidsgebeurtenisgeschiedenis ophalen als een tuple. (get event)

Example: ``microphone.get_events()``

This call clears the sound history before returning.

:return: A tuple of the event history with the most recent event last."""
    ...

def set_threshold(event: SoundEvent, value: int) -> None:
    """De drempelwaarde instellen voor een geluidsgebeurtenis.

Example: ``microphone.set_threshold(SoundEvent.LOUD, 250)``

A high threshold means the event will only trigger if the sound is very loud (>= 250 in the example).

:param event: Een geluidsgebeurtenis, zoals ``SoundEvent.LOUD`` of ``SoundEvent.QUIET``.
:param value: Het drempelniveau in het bereik 0-255."""
    ...

def sound_level() -> int:
    """Het geluidsdrukniveau ophalen.

Example: ``microphone.sound_level()``

:return: A representation of the sound pressure level in the range 0 to 255."""
    ...