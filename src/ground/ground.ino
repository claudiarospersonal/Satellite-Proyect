// Ground station: pass the data of the satellite to the computer and the commands to the satellite.

#include "alarm.h"
#include "commands.h"
#include "display.h"
#include "lora.h"
#include "orbit.h"
#include "telemetry.h"

void setup() {
  Serial.begin(9600);
  beginLora();
  beginAlarm();
  beginTelemetry();
  beginDisplay();
  Serial.println("Ground station ready");
}

void loop() {
  receiveTelemetry();
  readCommands();
  sendOrbitPosition();
  updateAlarm();
}
