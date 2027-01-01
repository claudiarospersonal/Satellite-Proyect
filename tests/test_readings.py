import pytest

from pc.readings import Readings


@pytest.fixture
def readings():
    return Readings()


def test_reads_a_complete_message(readings):
    fields = readings.add("#:12 1:23.5 2:45.0 3:31.2 5:23.41 4:91")
    assert list(readings.temperatures) == [23.5]
    assert list(readings.humidities) == [45.0]
    assert list(readings.echoes) == [(91.0, 31.2)]
    assert fields["5"] == 23.41


def test_the_message_number_is_not_a_reading(readings):
    readings.add("#:1 2:45.0 5:23.41 4:91")
    assert list(readings.temperatures) == []


def test_an_angle_without_distance_is_not_an_echo(readings):
    readings.add("#:3 1:23.5 5:23.41 4:91")
    assert list(readings.echoes) == []


def test_reads_temperatures_below_zero(readings):
    readings.add("#:4 1:-3.5 5:-3.20 4:91")
    assert list(readings.temperatures) == [-3.5]


@pytest.mark.parametrize("line", ["1!2", "Ground station ready", "POS 1.0 2.0", "POS 1.0 2.0 x"])
def test_ignores_other_lines(readings, line):
    assert readings.add(line) == {}
    assert not readings.positions


def test_reads_an_orbit_position(readings):
    readings.add("POS 6739643.50 -560732.44 330486.56")
    assert list(readings.positions) == [(6739643.5, -560732.44, 330486.56)]
