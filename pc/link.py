"""Talk to the ground station over USB."""

import queue
import threading

import serial

BAUD_RATE = 9600
ATTEMPTS = 5
CONFIRMATION_TIMEOUT_S = 1.6


class Link:
    def __init__(self, port):
        self.received = queue.Queue()
        self.confirmed = threading.Event()
        try:
            self.serial = serial.Serial(port, BAUD_RATE, timeout=1)
        except serial.SerialException as error:
            print(f"No ground station on {port}: {error}")
            self.serial = None
            return
        print("Connected to the ground station on", port)
        threading.Thread(target=self.receive, daemon=True).start()

    def receive(self):
        """Read lines until the cable is unplugged. This is the only code that reads the port."""
        while True:
            try:
                line = self.serial.readline().decode("utf-8", errors="ignore").strip()
            except (serial.SerialException, OSError) as error:
                print("Connection lost:", error)
                return
            if line == "OK":
                self.confirmed.set()
            elif line:
                self.received.put(line)

    def lines(self):
        """Return the lines received since the last call."""
        return [self.received.get() for _ in range(self.received.qsize())]

    def send(self, command):
        if self.serial is None:
            return
        try:
            self.serial.write(f"{command}\n".encode())
        except (serial.SerialException, OSError) as error:
            print(f"Could not send {command}: {error}")

    def send_until_confirmed(self, command):
        """Repeat a command until the satellite answers OK. Return True if it did."""
        for _ in range(ATTEMPTS):
            self.confirmed.clear()
            self.send(command)
            if self.confirmed.wait(CONFIRMATION_TIMEOUT_S):
                print(f"The satellite confirmed {command}")
                return True
        print(f"The satellite did not confirm {command}")
        return False

    def send_important(self, command):
        """Send a command with confirmation, without stopping the interface."""
        if self.serial is not None:
            threading.Thread(
                target=self.send_until_confirmed, args=(command,), daemon=True
            ).start()
