// Satellite: read the sensors, move the radar and send the data to the ground station.

#include "climate.h"
#include "commands.h"
#include "error_alarm.h"
#include "lora.h"
#include "radar.h"
#include "telemetry.h"

void setup() {
  Serial.begin(9600);
  beginLora();
  beginRadar();
  beginErrorAlarm();
  beginTelemetry();
  beginClimate();
  Serial.println("Satellite ready");
}

void loop() {
  sweepRadar();
  readCommands();
  readClimate();
  updateErrorAlarm();
  measureDistance();
  sendTelemetry();
}
