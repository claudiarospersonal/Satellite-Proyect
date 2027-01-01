# Satellite-Project, release 2

Adds an ultrasonic sensor on a servo, and a radar on the computer.

Group project by Arnau Prat Villarroya, Claudia Ros Núñez and Carla Luque Arrufat (group 14).
This branch keeps the original code of version 2. The `main` branch has the last version.

## What it does

- Keeps the temperature and humidity charts of release 1.
- The servo turns from 0 to 180 degrees and back in steps of 10, and measures the distance at each step.
- The interface draws the distances on a radar.

## Use it

1. In the Arduino IDE, install **DHT sensor library** (Adafruit) and **Servo** from the Library Manager.
2. Upload `src/satellite/satellite.ino` and `src/ground/ground.ino`, each to its board.
3. Set the port of the ground station in `device`, at the top of `pc/interface.py`.
4. In PowerShell, from the project folder:

       python -m venv .venv
       .venv\Scripts\Activate.ps1
       python -m pip install -r requirements.txt
       python main.py

## Code

| Path | Purpose |
|---|---|
| `main.py` | Opens the interface |
| `pc/interface.py` | Window and charts |
| `src/satellite/satellite.ino` | Reads the sensors and moves the servo |
| `src/ground/ground.ino` | Passes the messages to the computer and sounds the buzzer on errors |

## Changes from the original

None in the code. The files come from the `Versión_2` tag. The group edited both Arduino programs
later, on 28 November 2025, but those edits do not compile.
