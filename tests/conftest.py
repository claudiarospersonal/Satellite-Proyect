"""Replace the USB port with a simulated one."""

import queue

import pytest
import serial

from pc.link import Link


class FakePort:
    """The USB port of a ground station."""

    def __init__(self):
        self.incoming = queue.Queue()
        self.sent = []
        self.confirms_after = None  # number of attempts before the satellite answers OK

    def readline(self):
        line = self.incoming.get()
        if line is None:
            raise serial.SerialException("unplugged")
        return line

    def write(self, data):
        self.sent.append(data)
        if len(self.sent) == self.confirms_after:
            self.incoming.put(b"OK\r\n")


@pytest.fixture
def port(monkeypatch):
    fake = FakePort()
    monkeypatch.setattr(serial, "Serial", lambda *args, **kwargs: fake)
    yield fake
    fake.incoming.put(None)


@pytest.fixture
def link(port, monkeypatch):
    monkeypatch.setattr("pc.link.CONFIRMATION_TIMEOUT_S", 0.05)
    return Link("COM7")
