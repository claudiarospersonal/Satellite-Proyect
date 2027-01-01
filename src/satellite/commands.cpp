#include "commands.h"

#include <Arduino.h>

#include "climate.h"
#include "lora.h"
#include "radar.h"

static String loraLine;
static String usbLine;

// Return true if the ground station must receive an OK.
static bool runCommand(const String &command) {
  if (command.startsWith("RM:")) {
    pointRadar(command.substring(3).toInt());
    return false;  // the slider sends many of these and does not wait for them
  }
  if (command == "S1") climate.temperatureOn = false;
  else if (command == "S2") climate.humidityOn = false;
  else if (command == "S3") radar.distanceOn = false;
  else if (command == "R1") climate.temperatureOn = true;
  else if (command == "R2") climate.humidityOn = true;
  else if (command == "R3") radar.distanceOn = true;
  else if (command == "RS") stopRadar();
  else if (command == "RA" || command == "RR") resumeRadar();
  else return false;
  return true;
}

static void readPort(Stream &port, String &line) {
  while (port.available()) {
    char c = port.read();
    if (c != '\n') {
      line += c;
      continue;
    }
    line.trim();
    if (runCommand(line)) lora.println("OK");
    line = "";
  }
}

void readCommands() {
  readPort(lora, loraLine);
  readPort(Serial, usbLine);
}
