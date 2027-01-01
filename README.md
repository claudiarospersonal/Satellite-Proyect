# Satellite-Project, hardware tests

One small program for each part of the satellite. Use them to check the wires before you
upload the complete programs of the `main` branch.

Group project by Arnau Prat Villarroya, Claudia Ros Núñez and Carla Luque Arrufat (group 14).
This branch keeps the original code of the tests, with one folder for each program.

## Parts

| Folder | What it checks |
|---|---|
| `led` | LED on pin 5 |
| `buzzer` | Buzzer on pin 8 |
| `temperature_humidity` | DHT11 on pin 2 |
| `servo` | Servo on pin 9 |
| `distance` | Ultrasonic sensor: trigger on pin 10 and echo on pin 9 |
| `servo_distance` | Servo on pin 13 and ultrasonic sensor on pins 8 and 9 |
| `lcd_i2c` | LCD 1602 with an I2C adapter. Release 4 uses the LCD without adapter |
| `live_plot` | Live chart with matplotlib, without Arduino |

Some tests use other pins than the final satellite.

## Links

| Folder | What it checks |
|---|---|
| `serial_to_pc` | Arduino to computer over USB |
| `wired_link` | Satellite to ground station by cable |
| `lora_link` | Satellite to ground station over LoRa |
| `checksum` | Messages with a checksum that detects errors |
| `manual_servo` | Slider on the computer that moves the servo of the satellite |
| `mean_temperature` | Mean temperature that the satellite calculates, with the event log |
| `servo_distance_link` | Servo and distance with commands. **It does not compile**: `mySerial` is not declared |

`notes` has the event codes and an idea to change the speed of the servo.

Open each `.ino` in the Arduino IDE. The Python programs need `pyserial` and `matplotlib`,
and have the port at the top.
