#include "commands.h"

#include <Arduino.h>

#include "alarm.h"
#include "lora.h"
#include "orbit.h"

void readCommands() {
  while (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    if (command.startsWith("MAXT:")) setTemperatureLimit(command.substring(5).toFloat());
    else if (command.startsWith("FREQ:")) setOrbitInterval(command.substring(5).toInt());
    else lora.println(command);  // the rest is for the satellite
  }
}
