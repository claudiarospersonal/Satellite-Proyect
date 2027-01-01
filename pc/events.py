"""Save what happens during a session in events.log."""

from datetime import datetime

LOG_FILE = "events.log"

EVENTS = {
    201: ("COMMAND", "Stop temperature (S1)"),
    202: ("COMMAND", "Stop humidity (S2)"),
    203: ("COMMAND", "Stop distance (S3)"),
    204: ("COMMAND", "Resume temperature (R1)"),
    205: ("COMMAND", "Resume humidity (R2)"),
    206: ("COMMAND", "Resume distance (R3)"),
    207: ("COMMAND", "Move the servo by hand (RM)"),
    212: ("COMMAND", "Change the time between orbit positions (FREQ)"),
    213: ("COMMAND", "Stop the radar (RS)"),
    214: ("COMMAND", "Resume the radar (RR)"),
    215: ("COMMAND", "Change the temperature limit (MAXT)"),
    303: ("ALARM", "The satellite cannot read temperature or humidity (1!2)"),
    401: ("USER", "Note"),
    406: ("USER", "Ask for the mean temperature"),
}


def log_event(code, detail=""):
    kind, message = EVENTS[code]
    if detail:
        message = f"{message}: {detail}"
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S}\t{code}\t{kind}\t{message}"
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(line + "\n")
    print(line)
