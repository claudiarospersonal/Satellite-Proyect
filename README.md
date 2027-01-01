# Satellite-Project, release 3

Replaces the cable with LoRa, and adds manual control of the servo and an orbit view.

Group project by Arnau Prat Villarroya, Claudia Ros Núñez and Carla Luque Arrufat (group 14).
This branch keeps the original code of version 3. The `main` branch has the last version.

## What it does

- The satellite and the ground station talk over LoRa.
- Separate buttons stop and resume temperature and humidity.
- A slider points the servo by hand.
- The satellite sounds its buzzer when it cannot read temperature or humidity.
- The interface has an orbit view, but these Arduino programs do not send the position yet. Release 4 does.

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
| `src/satellite/satellite.ino` | Reads the sensors, moves the servo and runs the commands |
| `src/ground/ground.ino` | Passes the messages and the commands |

## Changes from the original

- The title says VERSION 3 instead of VERSION 2.
