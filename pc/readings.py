"""Turn the lines of the ground station into the values that the charts draw."""

import re
from collections import deque

FIELD = re.compile(r"(?:^|\s)([1-5]):\s*(-?\d+(?:\.\d+)?)")
TEMPERATURE, HUMIDITY, DISTANCE, ANGLE, MEAN = "12345"
SENSOR_ERROR = "1!2"


class Readings:
    def __init__(self):
        self.temperatures = deque(maxlen=50)
        self.humidities = deque(maxlen=50)
        self.echoes = deque(maxlen=5)  # (angle in degrees, distance in cm)
        self.positions = deque(maxlen=300)  # (x, y, z) in metres

    def add(self, line):
        """Save the values of a line. Return its fields by number."""
        if line.startswith("POS "):
            self.add_position(line)
            return {}
        fields = {number: float(value) for number, value in FIELD.findall(line)}
        if TEMPERATURE in fields:
            self.temperatures.append(fields[TEMPERATURE])
        if HUMIDITY in fields:
            self.humidities.append(fields[HUMIDITY])
        if DISTANCE in fields and ANGLE in fields:
            self.echoes.append((fields[ANGLE], fields[DISTANCE]))
        return fields

    def add_position(self, line):
        try:
            x, y, z = map(float, line.split()[1:])
        except ValueError:
            return  # the line arrived incomplete
        self.positions.append((x, y, z))
