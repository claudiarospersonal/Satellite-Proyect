#include "telemetry.h"

#include <Arduino.h>

#include "climate.h"
#include "lora.h"
#include "radar.h"

const int LED_PIN = 4;
const unsigned long SEND_INTERVAL_MS = 3000;

static int messageNumber = 1;
static unsigned long lastSend = 0;

void beginTelemetry() {
  pinMode(LED_PIN, OUTPUT);
}

void sendTelemetry() {
  if (millis() - lastSend < SEND_INTERVAL_MS) return;
  lastSend = millis();

  String message = "#:" + String(messageNumber++);
  if (climate.temperatureOn) message += " 1:" + String(climate.temperature, 1);
  if (climate.humidityOn) message += " 2:" + String(climate.humidity, 1);
  if (radar.distanceOn) message += " 3:" + String(radar.distance, 1);
  message += " 5:" + String(meanTemperature(), 2);
  message += " 4:" + String(radar.angle);
  lora.println(message);

  digitalWrite(LED_PIN, HIGH);
  delay(40);
  digitalWrite(LED_PIN, LOW);
}
