# Satellite-Project

A model satellite and its ground station, built with two Arduino boards that talk over
LoRa. The satellite measures temperature, humidity and distance. The ground station passes
the data to a computer, where you see it live and control the satellite.

[![Watch the demo video](docs/images/video.jpg)](docs/demo.mp4)

*Demo of version 4, 4 min 51 s. Music only, with English captions. Click the image to open it. [Captions as text](docs/demo.srt).*

We built it in the first year of our engineering degree, for a class project that started in
September 2025 and that we handed in in January 2026. All the parts come from an Arduino
kit, except the two LoRa modules and the 3D-printed boxes.

Group 14: Carla Luque Arrufat, Arnau Prat Villarroya and Claudia Ros Núñez.

**Contents:** [The build](#the-build) · [How it works](#how-it-works) · [Use it](#use-it) · [Build it](#build-it) ·
[Limits](#limits) · [Code](#code) · [Versions](#versions)

## The build

| Satellite | Ground station |
|---|---|
| ![Ultrasonic sensor on a servo above an Arduino and a breadboard](docs/images/satellite.jpg) | ![Black box with an LCD that shows a mean temperature of 21.6 C](docs/images/ground_station.jpg) |

*Left: the satellite in the white box, with the ground station in the black box below it.
Right: the front of the ground station, with its LCD, buzzer and LED.*

| First prototype | Distance sensor |
|---|---|
| ![Two Arduino boards, a DHT11 and LEDs on breadboards](docs/images/first_prototype.jpg) | ![Ultrasonic sensor on a servo, held in a hand](docs/images/distance_sensor.jpg) |

*Left: version 1, with the two boards joined by a cable. Right: the ultrasonic sensor on its
servo, before we printed the support.*

## How it works

```mermaid
flowchart LR
    D[DHT11] --> S[Satellite<br>Arduino]
    U[Ultrasonic sensor<br>on a servo] --> S
    S -- "LoRa: data every 3 s" --> G[Ground station<br>Arduino]
    G -- "LoRa: commands" --> S
    G --> L[LCD and buzzer]
    G -- "USB: data and orbit" --> C[Computer<br>Python interface]
    C -- "USB: commands" --> G
```

1. The satellite reads the DHT11 every 3 s and the distance every 80 ms, while the servo
   sweeps 180 degrees.
2. Every 3 s it sends one message with the last values and the mean of up to 50 temperatures.
3. The ground station passes the message to the computer, shows the mean on its LCD and
   sounds the buzzer after 3 means in a row over the limit.
4. The ground station also simulates a circular orbit at 400 km, 90 times faster than the
   real one, and sends the position to the computer.

### Messages

`#:12 1:23.5 2:45.0 3:31.2 5:23.41 4:91`

| Field | Value |
|---|---|
| `#` | Message number |
| `1` | Temperature, in °C |
| `2` | Humidity, in % |
| `3` | Distance, in cm. 0 means no echo |
| `4` | Servo angle, in degrees |
| `5` | Mean temperature, in °C |

The satellite sends `1!2` after 3 failed readings in a row. The ground station sends the
orbit as `POS x y z`, in metres.

### Commands

| Command | Action |
|---|---|
| `S1`, `S2`, `S3` | Stop temperature, humidity or distance |
| `R1`, `R2`, `R3` | Resume temperature, humidity or distance |
| `RS` | Stop the radar |
| `RR` or `RA` | Resume the automatic sweep |
| `RM:90` | Point the servo to an angle, from 0 to 180 |
| `MAXT:30` | Set the temperature limit. The ground station uses it |
| `FREQ:1000` | Set the milliseconds between orbit positions. The ground station uses it |

The satellite answers `OK` to the `S` and `R` commands, except `RM`. The interface repeats
`R3` and `RS` up to 5 times until the `OK` arrives.

## Use it

1. Check that both LoRa modules have their antenna.
2. Connect the ground station to the computer and power the satellite.
3. Set `GROUND_PORT` at the top of `main.py` to the port of the ground station.
4. Close the Serial Monitor of the Arduino IDE, because only one program can use the port.
5. Run `python main.py`.

| Button | What it shows or does |
|---|---|
| TEMP, HUM | Chart of the last 50 readings, with the mean of the last 10 temperatures |
| STOPTEMP, STOPHUM | Stop that reading on the satellite |
| RADAR | Radar with the last 5 echoes |
| RADAR MANUAL | Slider that points the servo |
| PARAR RADAR, REANUDAR RADAR | Stop and resume the sweep |
| ÓRBITA 3D, MAPA 2D | Orbit around the Earth, or its track on the map |
| FREQ ORBITA | Time between orbit positions |
| MEDIA | Mean temperature that the satellite calculates |
| ABRIR COMANDOS | Open an event log |

The menu at the top changes the language: Spanish, English or Chinese. The program saves
the commands, alarms and notes in `events.log`.

![The interface with the temperature chart, the radar and the 3D orbit](docs/images/interface.png)

*The interface, captured with simulated data.*

## Build it

### What you need

- 2 Arduino Uno boards. We used ELEGOO Uno R3
- From an Arduino kit: DHT11, ultrasonic sensor, servo, LCD 1602, 2 buzzers, 3 LEDs, resistors,
  breadboards and wires
- 2 LoRa modules with a serial port (UART) and their antennas
- A computer with Python and the Arduino IDE
- Optional: the 3D-printed boxes of the [satellite](https://www.tinkercad.com/things/03zUn7bJhpA-satelite)
  and the [ground station](https://www.tinkercad.com/things/28N9JQKFnjQ-tierra)

### Wire the satellite

| Part | Arduino pin |
|---|---|
| DHT11 data | 2 |
| Green LED, message sent | 4 |
| Red LED, sensor error | 6 |
| Buzzer | 7 |
| Ultrasonic sensor, trigger and echo | 8 and 9 |
| LoRa TXD and RXD | 10 and 11 |
| Servo signal | 13 |

### Wire the ground station

| Part | Arduino pin |
|---|---|
| LED, message received | 5 |
| Buzzer | 7 |
| LoRa TXD and RXD | 10 and 11 |
| LCD 1602: RS, E, D4, D5, D6, D7 | 13, 12, 6, 4, 3, 2 |

### Put the programs on the boards

1. In the Arduino IDE, install **DHT sensor library** (Adafruit), **Servo** and
   **LiquidCrystal** from the Library Manager.
2. Open `src/satellite/satellite.ino` and upload it to the satellite.
3. Open `src/ground/ground.ino` and upload it to the ground station.

Upload both. The messages of this version do not match the programs of older versions.

### Install the interface

In PowerShell, from the project folder:

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

The map downloads the coastlines the first time you open it, so it needs internet once.

## Limits

- The orbit is a simulation. The satellite does not measure its position.
- The satellite sends one distance every 3 s, so the radar shows few of the points that
  the sweep measures.
- The LoRa messages have no checksum, so the interface does not detect a corrupt number.

## Code

Each program has a master file that calls the functions of the others:

| Path | Purpose |
|---|---|
| `main.py` | **Master of the computer.** Opens the interface |
| `pc/window.py` | The window, its buttons and what they do |
| `pc/link.py` | Reads and writes the USB port |
| `pc/readings.py` | Turns the messages into values |
| `pc/charts.py` | Climate chart and radar |
| `pc/orbit.py` | 3D orbit and map |
| `pc/events.py` | Event log and its codes |
| `pc/languages.py` | Texts in the 3 languages |
| `src/satellite/satellite.ino` | **Master of the satellite** |
| `src/satellite/climate.cpp` | DHT11 and mean temperature |
| `src/satellite/radar.cpp` | Servo and ultrasonic sensor |
| `src/satellite/telemetry.cpp` | Builds and sends the message |
| `src/satellite/commands.cpp` | Runs the commands |
| `src/satellite/error_alarm.cpp` | LED and buzzer when a reading fails |
| `src/ground/ground.ino` | **Master of the ground station** |
| `src/ground/telemetry.cpp` | Passes the messages to the computer |
| `src/ground/commands.cpp` | Runs or passes the commands |
| `src/ground/alarm.cpp` | Buzzer and temperature limit |
| `src/ground/display.cpp` | LCD |
| `src/ground/orbit.cpp` | Orbit simulation |
| `lora.cpp`, in both folders | LoRa module |
| `tests/` | Unit tests of the interface |

The tests run without hardware:

    python -m pytest

## Versions

Each version has its own branch:

| Branch | What it added |
|---|---|
| `release-1` | Temperature and humidity over a cable, with charts |
| `release-2` | Distance sensor on a servo, and the radar |
| `release-3` | LoRa instead of the cable, manual servo and orbit |
| `release-4` | Confirmed commands, temperature limit, LCD, 3D orbit, map, languages and event log. Same as `main` |
| `hardware-tests` | One small program for each part |

Releases 1 to 3 keep the original code of the group. Release 4 is the original version 4
split into modules, with its errors fixed. We have not run the split version on the boards: the
demo shows the original. It compiles for the Arduino Uno, and its messages were checked against
the original in a simulation.
