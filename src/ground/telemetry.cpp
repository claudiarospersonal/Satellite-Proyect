#include "telemetry.h"

#include <Arduino.h>

#include "alarm.h"
#include "display.h"
#include "lora.h"

const int LED_PIN = 5;
const char MEAN_FIELD[] = " 5:";

static bool connected = false;

void beginTelemetry() {
  pinMode(LED_PIN, OUTPUT);
}

static void useMean(float mean) {
  checkTemperature(mean);
  if (connected) showMean(mean);
  else showConnected();
  connected = true;
}

void receiveTelemetry() {
  while (lora.available()) {
    String line = lora.readStringUntil('\n');
    line.trim();
    if (line.length() == 0) continue;
    Serial.println(line);
    if (line.indexOf("1!2") >= 0) soundAlarm(1000, 300);  // the satellite cannot read its DHT11

    int mean = line.indexOf(MEAN_FIELD);
    if (mean < 0) continue;
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
    useMean(line.substring(mean + 3).toFloat());
  }
}
