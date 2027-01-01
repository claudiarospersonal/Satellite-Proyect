# Satellite-Project, release 1

An Arduino satellite measures temperature and humidity and sends them by cable to a ground station. The computer draws them live.

Group project by Arnau Prat Villarroya, Claudia Ros Núñez and Carla Luque Arrufat (group 14).
This branch keeps the original code of version 1. The `main` branch has the last version.

## What it does

- Draws temperature, humidity or both, with the mean of the last 10 temperatures.
- Flashes a green LED after each good reading and a red one after a failed reading.
- Sounds the buzzer of the ground station when no data arrives.

## Use it

1. In the Arduino IDE, install **DHT sensor library** (Adafruit) from the Library Manager.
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
| `src/satellite/satellite.ino` | Reads the DHT11 every 3 s and sends the values |
| `src/ground/ground.ino` | Passes the values to the computer |

## Changes from the original

- The RADAR button is gone. It called a function that did not exist, and the program stopped at the start.
- The ground station prints `T:` and `H:`, which are the labels that the interface looks for.
- The title says VERSION 1 instead of VERSION 2.
