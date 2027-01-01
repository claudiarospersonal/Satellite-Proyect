import time

import serial

from pc.link import ATTEMPTS, Link


def wait_for_lines(link, count):
    found = []
    limit = time.monotonic() + 2
    while len(found) < count and time.monotonic() < limit:
        found += link.lines()
    return found


def test_keeps_the_lines_in_order_and_skips_empty_ones(link, port):
    for line in (b"#:1 1:23.5\r\n", b"\r\n", b"POS 1 2 3\r\n"):
        port.incoming.put(line)
    assert wait_for_lines(link, 2) == ["#:1 1:23.5", "POS 1 2 3"]


def test_sends_one_command_per_line(link, port):
    link.send("S1")
    assert port.sent == [b"S1\n"]


def test_repeats_until_the_satellite_confirms(link, port):
    port.confirms_after = 3
    assert link.send_until_confirmed("RS") is True
    assert port.sent == [b"RS\n"] * 3


def test_gives_up_without_confirmation(link, port):
    assert link.send_until_confirmed("RS") is False
    assert len(port.sent) == ATTEMPTS


def test_works_without_ground_station(monkeypatch):
    def no_port(*args, **kwargs):
        raise serial.SerialException("no such port")

    monkeypatch.setattr(serial, "Serial", no_port)
    link = Link("COM7")
    link.send("S1")
    link.send_important("RS")
    assert link.lines() == []
