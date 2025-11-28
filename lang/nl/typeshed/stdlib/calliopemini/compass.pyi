"""Gebruik het ingebouwde kompas."""

def calibrate() -> None:
    """Start het kalibratieproces. (kalibreren)

Example: ``compass.calibrate()``

An instructive message will be scrolled to the user after which they will need
to rotate the device in order to draw a circle on the LED display."""
    ...

def is_calibrated() -> bool:
    """Controleer of het kompas gekalibreerd is. (is gekalibreerd)

Example: ``compass.is_calibrated()``

:return: ``True`` if the compass has been successfully calibrated, ``False`` otherwise."""
    ...

def clear_calibration() -> None:
    """Maakt de kalibratie ongedaan, waardoor het kompas opnieuw ongekalibreerd is. (kalibratie wissen)

Example: ``compass.clear_calibration()``"""
    ...

def get_x() -> int:
    """Verkrijg de magnetische veldsterkte op de ``x``-as. (verkrijg x)

Example: ``compass.get_x()``

Call ``calibrate`` first or the results will be inaccurate.

:return: A positive or negative integer in nano tesla representing the magnitude and direction of the field."""
    ...

def get_y() -> int:
    """Verkrijg de magnetische veldsterkte op de ``y``-as. (verkrijg y)

Example: ``compass.get_y()``

Call ``calibrate`` first or the results will be inaccurate.

:return: A positive or negative integer in nano tesla representing the magnitude and direction of the field."""
    ...

def get_z() -> int:
    """Verkrijg de magnetische veldsterkte op de ``z``-as. (verkrijg z)

Example: ``compass.get_z()``

Call ``calibrate`` first or the results will be inaccurate.

:return: A positive or negative integer in nano tesla representing the magnitude and direction of the field."""
    ...

def heading() -> int:
    """Verkrijg de kompasrichting. (richting)

Example: ``compass.heading()``

:return: An integer in the range from 0 to 360, representing the angle in degrees, clockwise, with north as 0."""
    ...

def get_field_strength() -> int:
    """Verkrijg de grootte van het magnetische veld rond het apparaat. (verkrijg veldsterkte)

Example: ``compass.get_field_strength()``

:return: An integer indication of the magnitude of the magnetic field in nano tesla."""
    ...